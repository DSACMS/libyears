"""Resolve only validated named-wheel metadata inside the qualified worker."""

from collections import defaultdict
from dataclasses import dataclass
import sys

from packaging.markers import default_environment
from packaging.metadata import InvalidMetadata, Metadata, parse_email
from packaging.requirements import Requirement
from packaging.specifiers import InvalidSpecifier, SpecifierSet
from packaging.tags import sys_tags
from packaging.utils import InvalidWheelFilename, canonicalize_name, parse_wheel_filename
from packaging.version import Version
from resolvelib import AbstractProvider, BaseReporter, Resolver

from .model import RegistryFailure
from .pypi import INVALID_REGISTRY_RESPONSE
from .pypi_preview_http import ResponseError, SourceRefused

_LEGACY_METADATA = frozenset({"1.0", "1.1", "1.2", "2.1", "2.2", "2.3"})


@dataclass(frozen=True)
class Wheel:
    name: str
    version: Version
    filename: str


class IneligibleMetadata(ValueError):
    """A candidate cannot satisfy the reviewed Core Metadata rules."""


class RefusedWheel(ValueError):
    def __init__(self, wheel):
        self.wheel = wheel


def _metadata(body):
    try:
        return Metadata.from_email(body), False
    except ExceptionGroup as error:
        raw, unparsed = parse_email(body)
        version = raw.get("metadata_version")
        if (not unparsed and version in _LEGACY_METADATA and "license_files" in raw
                and error.exceptions and all(
                    isinstance(issue, InvalidMetadata) and issue.field == "license-file"
                    and str(issue) == f"license-file introduced in metadata version 2.4, not {version}"
                    for issue in error.exceptions
                )):
            # This known legacy field cannot influence resolution or measurement.
            # Revalidate the remaining fields; retain the source bytes unchanged.
            del raw["license_files"]
            try:
                return Metadata.from_raw(raw), True
            except ExceptionGroup:
                pass
        raise IneligibleMetadata("invalid Core Metadata") from None


class WheelProvider(AbstractProvider):
    def __init__(self, reader):
        self.reader = reader
        self.tag_order = {tag: rank for rank, tag in enumerate(sys_tags())}
        self.environment = default_environment()
        self.environment["extra"] = ""
        self.python = self.environment["python_full_version"]
        self.dependencies = {}
        self.ineligible = set()
        self.diagnostics = defaultdict(set)

    def identify(self, requirement_or_candidate):
        return canonicalize_name(requirement_or_candidate.name)

    def get_preference(self, identifier, resolutions, candidates, information, backtrack_causes):
        return identifier

    def is_satisfied_by(self, requirement, candidate):
        return self.identify(requirement) == candidate.name and requirement.specifier.contains(candidate.version)

    def find_matches(self, identifier, requirements, incompatibilities):
        constraints = tuple(requirements[identifier])
        excluded = set(incompatibilities[identifier])
        versions = defaultdict(list)
        for row in self.reader.index(identifier):
            filename = row.get("filename")
            if type(filename) is not str:
                raise ResponseError("invalid Simple wheel filename")
            yanked = row.get("yanked", False)
            if yanked is not False and yanked is not True and not isinstance(yanked, str):
                raise ResponseError("invalid release eligibility in Simple response")
            if yanked is not False or not filename.endswith(".whl"):
                continue
            try:
                name, version, build, tags = parse_wheel_filename(filename)
            except InvalidWheelFilename:
                raise ResponseError("invalid Simple wheel filename") from None
            if name != identifier:
                raise SourceRefused("wheel project disagrees with admitted name")
            common = tags.intersection(self.tag_order)
            wheel = Wheel(name, version, filename)
            if not common or version.is_prerelease or wheel in excluded or wheel in self.ineligible:
                continue
            if not all(self.is_satisfied_by(requirement, wheel) for requirement in constraints):
                continue
            requires_python = row.get("requires-python")
            if requires_python is not None:
                try:
                    if not isinstance(requires_python, str):
                        raise InvalidSpecifier
                    if not SpecifierSet(requires_python).contains(self.python):
                        continue
                except InvalidSpecifier:
                    self.diagnostics["invalid_index_requires_python"].add(wheel)
                    continue
            present = [row[key] for key in ("core-metadata", "data-dist-info-metadata", "dist-info-metadata")
                       if key in row]
            if not present or all(value is False or value is True for value in present) and all(
                    value is present[0] for value in present):
                continue  # no advertised digest to authorize this sidecar
            rank = min(self.tag_order[tag] for tag in common)
            versions[version].append((rank, build, filename, wheel))

        # Select the most preferred compatible wheel of each version.
        # Leave sidecar requests until resolvelib evaluates that candidate.
        return [min(versions[version], key=lambda item: item[:3])[3]
                for version in sorted(versions, reverse=True)]

    def get_dependencies(self, candidate):
        if candidate in self.dependencies:
            return self.dependencies[candidate]
        body = self.reader.metadata(candidate.name, candidate.filename)
        try:
            metadata, legacy_license = _metadata(body)
        except IneligibleMetadata:
            raise RefusedWheel(candidate) from None
        if canonicalize_name(metadata.name) != candidate.name or metadata.version != candidate.version:
            raise ResponseError("wheel metadata identity mismatch")
        if metadata.requires_python is not None and not metadata.requires_python.contains(self.python):
            raise RefusedWheel(candidate)
        requirements = []
        for dependency in metadata.requires_dist or ():
            if dependency.marker is not None and not dependency.marker.evaluate(self.environment):
                continue
            if dependency.url is not None or dependency.extras:
                raise SourceRefused("unsupported active dependency source")
            name = canonicalize_name(dependency.name, validate=True)
            requirements.append(Requirement(name + str(dependency.specifier)))
        # Authorize new names only after every requirement in this sidecar was
        # checked. A refused sidecar cannot make another project reachable.
        for requirement in requirements:
            self.reader.allow_dependency(requirement.name)
        self.dependencies[candidate] = tuple(requirements)
        if legacy_license:
            self.diagnostics["legacy_license_file"].add(candidate)
        return self.dependencies[candidate]


def resolve_direct(reader, direct):
    provider = WheelProvider(reader)
    roots = [Requirement(item.name + (f">={item.minimum}" if item.minimum is not None else ""))
             for item in direct]
    while True:
        try:
            mapping = Resolver(provider, BaseReporter()).resolve(roots, max_rounds=sys.maxsize).mapping
            break
        except RefusedWheel as error:
            # Invalid semantic metadata cannot make any dependency eligible.
            # Retry selection from retained listings with this wheel excluded.
            provider.ineligible.add(error.wheel)
    # Check graph closure before a single age request. Only admitted direct
    # names will be included in the returned dates and selection identities.
    pending = list(roots)
    visited = set()
    while pending:
        requirement = pending.pop()
        name = provider.identify(requirement)
        wheel = mapping.get(name)
        if wheel not in provider.dependencies or not provider.is_satisfied_by(requirement, wheel):
            raise ResponseError("incomplete resolved graph")
        if name not in visited:
            pending.extend(provider.dependencies[wheel])
            visited.add(name)
    if visited != mapping.keys():
        raise ResponseError("unexpected selections outside the resolved graph")
    rows = []
    for item in direct:
        version = str(mapping[item.name].version)
        try:
            row = reader.lookup(item.name, version)
        except OverflowError:
            # Malformed registry timestamps can overflow when normalized to UTC.
            row = RegistryFailure(item.name, version, INVALID_REGISTRY_RESPONSE)
        rows.append(row)
    return rows, {field: len(wheels) for field, wheels in provider.diagnostics.items()}
