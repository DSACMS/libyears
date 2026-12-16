"""Private one-shot protocol for the installed Python preview worker."""

from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
import os
import platform
import re
import stat
import sys

from . import pypi
from .model import RegistryFailure, RegistryResult
from .requirements import _without_inline_comment, normalize_name

PROTOCOL = 1
INPUT_LIMIT = 1024 * 1024
MESSAGE_LIMIT = 8 * 1024 * 1024
TOOL_VERSIONS = {"packaging": "26.0", "resolvelib": "1.2.1"}
ROLES = ("index", "sidecar", "age")
TERMINAL_REASONS = frozenset({
    "resolver_boundary_unavailable", "resolver_unavailable", "resolver_source_refused",
    "resolver_failed", "resolver_timeout", "resolver_protocol_error",
})
AGE_REASONS = frozenset({
    pypi.PACKAGE_NOT_FOUND, pypi.VERSION_NOT_FOUND, pypi.RELEASE_DATE_MISSING,
    pypi.NO_STABLE_RELEASE, pypi.REGISTRY_ERROR, pypi.INVALID_REGISTRY_RESPONSE,
})
DIAGNOSTICS = frozenset({"legacy_license_file", "invalid_index_requires_python"})
_NAME = r"[A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?"
_ROOT = re.compile(rf"({_NAME})(?:[ \t]*>=[ \t]*([0-9]+(?:\.[0-9]+)*))?")
_MINIMUM = re.compile(r"[0-9]+(?:\.[0-9]+)*")
_SHA256 = re.compile(r"[0-9a-f]{64}")


class PreviewFailure(ValueError):
    def __init__(self, reason, runtime=None):
        super().__init__(reason)
        self.reason = reason
        self.runtime = runtime


@dataclass(frozen=True, slots=True)
class Declaration:
    name: str
    minimum: str | None


@dataclass(frozen=True, slots=True)
class Runtime:
    python: str
    system: str
    machine: str
    macos: str

    def wire(self):
        return {"python": self.python, "system": self.system, "machine": self.machine,
                "macos": self.macos, **TOOL_VERSIONS}


@dataclass(frozen=True, slots=True)
class PreviewEvidence:
    """Public outcome of one static-first Python scan."""

    status: str = "not_attempted"
    reason: str | None = None
    runtime: Runtime | None = None

    @property
    def contains_measurements(self):
        return self.status in ("partial", "complete")


@dataclass(frozen=True, slots=True)
class Preview:
    declaration_sha256: str
    runtime: Runtime
    rows: tuple[RegistryResult | RegistryFailure, ...]
    request_counts: dict[str, int]
    diagnostics: dict[str, int]


def current_runtime():
    return Runtime(platform.python_version(), sys.platform, platform.machine(), platform.mac_ver()[0])


def admit_declarations(body):
    if type(body) is not bytes or not 0 < len(body) <= INPUT_LIMIT:
        raise PreviewFailure("resolver_source_refused")
    try:
        text = body.decode("utf-8")
    except UnicodeError:
        raise PreviewFailure("resolver_source_refused") from None
    direct = {}
    for line in text.splitlines():
        # Use the same line boundaries as static requirement discovery.
        content = _without_inline_comment(line)
        if not content:
            continue
        match = _ROOT.fullmatch(content)
        if match is None:
            raise PreviewFailure("resolver_source_refused")
        name = normalize_name(match[1])
        if name in direct:
            raise PreviewFailure("resolver_source_refused")
        direct[name] = Declaration(name, match[2])
    if not direct:
        raise PreviewFailure("resolver_source_refused")
    return tuple(direct.values())


def _require(valid):
    if not valid:
        raise PreviewFailure("resolver_protocol_error")


def _shape(value, fields):
    _require(type(value) is dict and value.keys() == fields)


def files_available():
    return bool(getattr(os, "O_NOFOLLOW", 0) and getattr(os, "O_NONBLOCK", 0))


def write_message(path, value):
    body = json.dumps(value, allow_nan=False, separators=(",", ":")).encode("utf-8")
    _require(len(body) <= MESSAGE_LIMIT)
    temporary = path.with_suffix(".tmp")
    with temporary.open("xb") as stream:
        stream.write(body)
    os.replace(temporary, path)


def read_message(path):
    # Same guarded regular-file pattern as the owned Maven/NuGet workers.
    _require(files_available())
    before = path.lstat()
    _require(stat.S_ISREG(before.st_mode) and 0 < before.st_size <= MESSAGE_LIMIT)
    descriptor = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(descriptor, "rb") as stream:
        opened = os.fstat(stream.fileno())
        _require(stat.S_ISREG(opened.st_mode) and
                 (opened.st_dev, opened.st_ino, opened.st_size) ==
                 (before.st_dev, before.st_ino, before.st_size))
        body = stream.read(MESSAGE_LIMIT + 1)
    _require(len(body) == before.st_size)
    return pypi.decode_preview_json(body)


def make_request(body, direct, runtime, trust):
    return {"protocol": PROTOCOL, "declaration_sha256": hashlib.sha256(body).hexdigest(),
            "runtime": runtime.wire(), "direct": [[item.name, item.minimum] for item in direct],
            "trust": trust}


def read_request(value, runtime):
    _shape(value, {"protocol", "declaration_sha256", "runtime", "direct", "trust"})
    _require(type(value["protocol"]) is int and value["protocol"] == PROTOCOL)
    _require(value["runtime"] == runtime.wire())
    digest = value["declaration_sha256"]
    _require(type(digest) is str and _SHA256.fullmatch(digest))
    entries = value["direct"]
    _require(type(entries) is list and entries)
    direct = {}
    size = 0
    for entry in entries:
        _require(type(entry) is list and len(entry) == 2)
        name, minimum = entry
        _require(type(name) is str and re.fullmatch(_NAME, name) and normalize_name(name) == name
                 and name not in direct)
        _require(minimum is None or (type(minimum) is str and _MINIMUM.fullmatch(minimum)))
        size += len(name) + (2 + len(minimum) if minimum is not None else 0) + 1
        _require(size <= INPUT_LIMIT + 1)
        direct[name] = Declaration(name, minimum)
    return tuple(direct.values())


def _timestamp(value):
    _require(type(value) is str and re.fullmatch(
        r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]{1,6})?Z", value))
    return datetime.fromisoformat(value[:-1] + "+00:00")


def _date_text(value):
    return value.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


def row_message(row):
    item = {"name": row.name, "version": row.used_version}
    if isinstance(row, RegistryFailure):
        return {**item, "reason": row.reason}
    if not _version_token(row.latest_stable_version):
        return {**item, "reason": pypi.INVALID_REGISTRY_RESPONSE}
    return {**item, "used_date": _date_text(row.used_release_time),
            "latest_version": row.latest_stable_version, "latest_date": _date_text(row.latest_stable_release_time)}


def reply_message(request, rows, counts, diagnostics):
    return {"protocol": PROTOCOL, "declaration_sha256": request["declaration_sha256"],
            "runtime": request["runtime"], "rows": [row_message(row) for row in rows],
            "request_counts": counts, "diagnostics": diagnostics}


def failure_message(reason):
    return {"protocol": PROTOCOL, "reason": reason}


def _version_token(value):
    # Latest comparison versions retain the established PyPI parser's policy.
    return type(value) is str and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._!+\-]*", value)


def decode_reply(value, request, direct, runtime):
    if type(value) is dict and value.keys() == {"protocol", "reason"}:
        _require(type(value["protocol"]) is int and value["protocol"] == PROTOCOL
                 and type(value["reason"]) is str and value["reason"] in TERMINAL_REASONS)
        raise PreviewFailure(value["reason"])
    _shape(value, {"protocol", "declaration_sha256", "runtime", "rows", "request_counts", "diagnostics"})
    _require(type(value["protocol"]) is int and value["protocol"] == PROTOCOL
             and value["declaration_sha256"] == request["declaration_sha256"]
             and value["runtime"] == request["runtime"])
    counts, diagnostics = value["request_counts"], value["diagnostics"]
    _shape(counts, set(ROLES))
    _require(all(type(count) is int and count >= 0 for count in counts.values()))
    _require(type(diagnostics) is dict and diagnostics.keys() <= DIAGNOSTICS and
             all(type(count) is int and count > 0 for count in diagnostics.values()))
    # The parent imports these only after verifying the installed tooling roots.
    from packaging.specifiers import SpecifierSet
    from packaging.version import Version

    expected = {item.name: item for item in direct}
    _require(type(value["rows"]) is list and len(value["rows"]) == len(expected))
    rows = {}
    for item in value["rows"]:
        _require(type(item) is dict)
        name, version = item.get("name"), item.get("version")
        _require(type(name) is str and name in expected and name not in rows and _version_token(version))
        parsed = Version(version)
        minimum = expected[name].minimum
        _require(str(parsed) == version and not parsed.is_prerelease
                 and (minimum is None or SpecifierSet(f">={minimum}").contains(parsed)))
        if "reason" in item:
            _shape(item, {"name", "version", "reason"})
            _require(type(item["reason"]) is str and item["reason"] in AGE_REASONS)
            rows[name] = RegistryFailure(name, version, item["reason"])
        else:
            _shape(item, {"name", "version", "used_date", "latest_version", "latest_date"})
            _require(_version_token(item["latest_version"]))
            used, latest = _timestamp(item["used_date"]), _timestamp(item["latest_date"])
            _require(item["latest_version"] != version or latest == used)
            rows[name] = RegistryResult(name, version, used, item["latest_version"], latest)
    return Preview(request["declaration_sha256"], runtime, tuple(rows[item.name] for item in direct),
                   counts, diagnostics)
