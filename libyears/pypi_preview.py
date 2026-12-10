"""Attempt-local admission and retrieval for Libyears' public PyPI preview."""

from collections import OrderedDict
from email.parser import BytesHeaderParser
import hashlib
import re

from . import pypi, pypi_preview_http as http
from .model import RegistryFailure
from .pypi_preview_http import PreviewStopped, ResponseError, SourceRefused
from .registry import select_tls_context

JSON_LIMIT = 8 * 1024 * 1024
SIDECAR_LIMIT = 256 * 1024
CACHE_LIMIT = 32 * 1024 * 1024
_SIMPLE = b"application/vnd.pypi.simple.v1+json"
_METADATA = (b"application/octet-stream", b"text/plain", b"binary/octet-stream")
_NAME = re.compile(r"[a-zA-Z0-9](?:[a-zA-Z0-9._-]*[a-zA-Z0-9])?")
_WHEEL = re.compile(
    r"(?P<name>[a-zA-Z0-9][a-zA-Z0-9_.]*)-(?P<version>[0-9][a-zA-Z0-9_.!+]*)"
    r"(?:-[0-9][a-zA-Z0-9_]*)?(?:-[a-zA-Z0-9_.]+){3}\.whl"
)
_ARTIFACT_PREFIX = "https://files.pythonhosted.org"
_ARTIFACT_PATH = re.compile(r"/packages/[0-9a-f]{2}/[0-9a-f]{2}/[0-9a-f]{60}/")
_SHA256 = re.compile(r"[0-9a-f]{64}")
_DIGEST_FIELDS = ("core-metadata", "data-dist-info-metadata", "dist-info-metadata")


def _name(value):
    if not isinstance(value, str) or not _NAME.fullmatch(value):
        return None
    return re.sub(r"[-_.]+", "-", value).lower()


def _simple_index(body, name):
    try:
        index = pypi.decode_preview_json(body)
        if (_name(index["name"]) == name and re.fullmatch(r"1\.[0-9]+", index["meta"]["api-version"])
                and isinstance(index["files"], list)
                and all(isinstance(row, dict) for row in index["files"])):
            return index["files"]
    except (KeyError, TypeError, ValueError, RecursionError):
        pass
    raise ResponseError("invalid Simple project response")


def _metadata_digest(row):
    values = [row[key] for key in _DIGEST_FIELDS if key in row]
    if not values or not isinstance(values[0], dict) or any(value != values[0] for value in values):
        return None
    digest = values[0].get("sha256")
    return digest if isinstance(digest, str) and _SHA256.fullmatch(digest) else None


def _identity(body, name, version):
    headers = BytesHeaderParser().parsebytes(body)
    if headers.defects or headers.get_unixfrom() is not None:
        raise ResponseError("invalid wheel metadata framing")
    fields = list(headers.raw_items())
    names = [value for key, value in fields if key.lower() == "name"]
    versions = [value for key, value in fields if key.lower() == "version"]
    # Core Metadata identity consists of literal tokens. Do not let email
    # header decoding turn an encoded value into an apparently valid token.
    if len(names) != 1 or len(versions) != 1 or _name(names[0]) != name or versions[0] != version:
        raise ResponseError("wheel metadata identity mismatch")


class PublicPyPIPreview:
    """One preview attempt. The worker admits transitive names after validation."""

    def __init__(self, direct_names, *, context=None):
        self._direct = frozenset(_name(name) for name in direct_names)
        if None in self._direct:
            raise SourceRefused("unsupported direct source")
        self._named = set(self._direct)
        self._context = context
        self._stop = None
        self._seen = set()
        self._cache = OrderedDict()
        self._cache_bytes = 0
        self._counts = dict.fromkeys(("index", "sidecar", "age"), 0)

    @property
    def request_counts(self):
        return self._counts.copy()

    def _check_running(self):
        if self._stop is not None:
            raise type(self._stop)(str(self._stop))

    def _refuse(self, reason):
        self._stop = SourceRefused(reason)
        self._check_running()

    def allow_dependency(self, name):
        """Admit a named dependency from worker-validated metadata."""
        self._check_running()
        normalized = _name(name)
        if normalized is None:
            self._refuse("unsupported dependency source")
        self._named.add(normalized)

    def _require_name(self, name, names):
        self._check_running()
        normalized = _name(name)
        if normalized is None or normalized not in names:
            self._refuse("unadmitted package source")
        return normalized

    def _get(self, role, host, path, media_types, limit):
        self._check_running()
        key = (role, path)
        if key in self._cache:
            self._cache.move_to_end(key)
            return self._cache[key]
        if key in self._seen:
            raise ResponseError("response unavailable for replay")
        self._seen.add(key)

        def count_request():
            self._counts[role] += 1

        try:
            if self._context is None:
                try:
                    self._context, _ = select_tls_context()
                except OSError:
                    raise PreviewStopped("verified trust unavailable") from None
            body = http._get_verified(host, path, context=self._context,
                            accept=", ".join(item.decode("ascii") for item in media_types),
                            allowed_types=media_types, limit=limit, on_request=count_request)
        except PreviewStopped as stopped:
            self._stop = stopped
            raise
        size = len(body) + len(path) + 256
        while self._cache and self._cache_bytes + size > CACHE_LIMIT:
            old_key, oldest = self._cache.popitem(last=False)
            self._cache_bytes -= len(oldest) + len(old_key[1]) + 256
        if size <= CACHE_LIMIT:
            self._cache[key] = body
            self._cache_bytes += size
        return body

    def index(self, name):
        """Return Simple file records for an admitted name."""
        name = self._require_name(name, self._named)
        body = self._get("index", "pypi.org", f"/simple/{name}/", (_SIMPLE,), JSON_LIMIT)
        return _simple_index(body, name)

    def metadata(self, name, filename):
        """Verify the advertised SHA-256, then bind the Name and Version headers."""
        name = self._require_name(name, self._named)
        wheel = _WHEEL.fullmatch(filename) if isinstance(filename, str) else None
        if wheel is None or _name(wheel["name"]) != name:
            self._refuse("unsupported wheel source")
        # The caller must have obtained this candidate from index(). Never turn
        # a supplied path into an index fetch or trust a caller-owned URL/digest.
        index_body = self._cache.get(("index", f"/simple/{name}/"))
        if index_body is None:
            if ("index", f"/simple/{name}/") in self._seen:
                raise ResponseError("Simple response unavailable for wheel binding")
            self._refuse("wheel source has no admitted Simple response")
        matches = [row for row in _simple_index(index_body, name) if row.get("filename") == filename]
        if len(matches) != 1:
            self._refuse("wheel source is missing or ambiguous in Simple response")
        row = matches[0]
        url = row.get("url")
        if not isinstance(url, str) or not url.startswith(_ARTIFACT_PREFIX):
            self._refuse("wheel URL is outside the allowed artifact route")
        path = url[len(_ARTIFACT_PREFIX):]
        if not path.endswith(filename) or not _ARTIFACT_PATH.fullmatch(path[:-len(filename)]):
            self._refuse("wheel URL is outside the allowed artifact route")
        digest = _metadata_digest(row)
        if digest is None:
            self._refuse("wheel sidecar lacks an unambiguous advertised SHA-256")
        body = self._get("sidecar", "files.pythonhosted.org", path + ".metadata",
                         _METADATA, SIDECAR_LIMIT)
        if hashlib.sha256(body).hexdigest() != digest:
            raise ResponseError("wheel metadata digest mismatch")
        _identity(body, name, wheel["version"])
        return body

    def lookup(self, name, used_version):
        """Supply the existing PyPI release-date parser for an admitted direct name."""
        name = self._require_name(name, self._direct)
        try:
            body = self._get("age", "pypi.org", f"/pypi/{name}/json",
                             (b"application/json",), JSON_LIMIT)
        except ResponseError as error:
            reason = pypi.PACKAGE_NOT_FOUND if error.status == 404 else pypi.REGISTRY_ERROR
            return RegistryFailure(name, used_version, reason, str(error))
        return pypi.release_dates(name, used_version, body, require_project_identity=True)
