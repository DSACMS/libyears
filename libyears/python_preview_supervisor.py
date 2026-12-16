"""Qualify and supervise the fixed Python preview worker from an installed or checkout scan."""

from dataclasses import dataclass
from importlib import metadata, util
from importlib.machinery import PathFinder
from pathlib import Path
import json
import os
import socket
import ssl
import subprocess
import sys
import sysconfig
import tempfile
import time
import tomllib

from . import pypi_preview_http
from .pypi_preview import PublicPyPIPreview
from .python_preview_protocol import (
    PreviewFailure, TOOL_VERSIONS, admit_declarations, current_runtime, decode_reply,
    files_available, make_request, read_message, write_message,
)
from .python_preview_trust import select_trust, verified_context

WORKER_SECONDS = 120.0
CLEANUP_SECONDS = 0.5
_DISTRIBUTION = "dsacms-libyears"
_WORKER = "python_preview_worker.py"


@dataclass(frozen=True, slots=True)
class Installation:
    executable: Path
    entry: Path


def _owns_file(distribution, site, relative):
    expected = site / relative
    return (relative in {item.as_posix() for item in distribution.files or ()}
            and expected.is_file() and expected.resolve() == expected
            and Path(distribution.locate_file(relative)).resolve() == expected)


def _package_matches(root, recorded=None):
    """Check package files and already-loaded modules against the selected root."""
    package = root.name
    found = set()
    for path in root.rglob("*"):
        if path.is_symlink():
            return False
        if path.suffix == ".py":
            if not path.is_file():
                return False
            found.add(path)
        elif path.suffix in {".so", ".pyd"} or (path.suffix == ".pyc" and path.parent.name != "__pycache__"):
            return False
    if not found or (recorded is not None and found != recorded):
        return False

    # Parent reuse of already imported tooling must obey the same roots as the
    # isolated child. A matching top-level package alone cannot establish that.
    for name, module in tuple(sys.modules.items()):
        if not (name == package or name.startswith(package + ".")):
            continue
        if module is None:
            return False
        spec = getattr(module, "__spec__", None)
        origin = getattr(spec, "origin", None)
        loaded_from = getattr(module, "__file__", None)
        if not origin or not loaded_from or Path(origin).resolve() not in found or (
                Path(loaded_from).resolve() != Path(origin).resolve()):
            return False
        search = getattr(module, "__path__", None)
        if search is not None and [Path(path).resolve() for path in search] != [Path(origin).resolve().parent]:
            return False
    return True


def _owns_package(distribution, site, package):
    recorded = {site / item.as_posix() for item in distribution.files or ()
                if item.parts[0] == package and item.suffix == ".py"}
    return _package_matches(site / package, recorded)


def _checkout_package(root):
    # Authority comes from the CLI's own package in the invoked checkout.
    # The path being scanned never participates in worker selection.
    project = root.parent / "pyproject.toml"
    if (root != Path.cwd() / "libyears" or root.resolve() != root
            or not project.is_file() or project.is_symlink()
            or not all((root / name).is_file() for name in ("__init__.py", _WORKER))):
        return False
    with project.open("rb") as stream:
        manifest = tomllib.load(stream)
    return (manifest.get("project", {}).get("name") == _DISTRIBUTION
            and _package_matches(root))


def qualify_installation(runtime):
    if (sys.implementation.name != "cpython" or sys.version_info[:2] != (3, 11)
            or runtime.system != "darwin" or runtime.machine != "arm64"
            or not runtime.macos or sys.prefix == sys.base_prefix):
        raise PreviewFailure("resolver_unavailable")
    prefix = Path(sys.prefix).resolve()
    site = prefix / "lib" / "python3.11" / "site-packages"
    executable = Path(sys.executable).absolute()
    if (Path(sysconfig.get_path("purelib")).resolve() != site or not site.is_dir()
            or executable.parent.resolve() != prefix / "bin" or not executable.is_file()
            or not (prefix / "pyvenv.cfg").is_file()):
        raise PreviewFailure("resolver_unavailable")

    package_root = Path(__file__).resolve().parent
    expected = {name: name for name in TOOL_VERSIONS}
    if package_root == site / "libyears":
        expected[_DISTRIBUTION] = "libyears"
    elif not _checkout_package(package_root):
        raise PreviewFailure("resolver_unavailable")

    installed = metadata.Distribution.discover(path=[str(site)])
    owned = {}
    for dist in installed:
        name = dist.metadata.get("Name", "").lower().replace("_", "-")
        if name not in expected:
            continue
        if name in owned:
            raise PreviewFailure("resolver_unavailable")
        owned[name] = dist
    if owned.keys() != expected.keys():
        raise PreviewFailure("resolver_unavailable")
    for name, package in expected.items():
        dist = owned[name]
        relative = f"{package}/__init__.py"
        spec = PathFinder.find_spec(package, [str(site)])
        direct_url = dist.read_text("direct_url.json")
        manifest = [item.as_posix() for item in dist.files or ()
                    if len(item.parts) == 2 and item.parts[0].endswith(".dist-info")
                    and item.name == "METADATA"]
        loaded = sys.modules.get(package)
        search = getattr(loaded, "__path__", None) if loaded is not None else (
            spec.submodule_search_locations if spec is not None else None)
        if (spec is None or not spec.origin or Path(spec.origin).resolve() != site / relative
                or search is None or [Path(path).resolve() for path in search] != [site / package]
                or len(manifest) != 1 or not _owns_file(dist, site, manifest[0])
                or not _owns_file(dist, site, relative) or not _owns_package(dist, site, package)
                or (name in TOOL_VERSIONS and dist.version != TOOL_VERSIONS[name])
                or (direct_url and json.loads(direct_url).get("dir_info", {}).get("editable"))):
            raise PreviewFailure("resolver_unavailable")
    entry = package_root / _WORKER
    if _DISTRIBUTION in owned and not all(
        _owns_file(owned[_DISTRIBUTION], site, f"libyears/{name}")
        for name in (_WORKER, Path(__file__).name)
    ):
        raise PreviewFailure("resolver_unavailable")
    return Installation(executable, entry)


def _bind_packaging(installation):
    """Load the approved package for parent reply checks without searching sys.path."""
    if "packaging" in sys.modules:
        return  # Qualification already checked its origin and package search paths.
    site = installation.executable.parent.resolve().parent / "lib" / "python3.11" / "site-packages"
    spec = PathFinder.find_spec("packaging", [str(site)])
    if spec is None or spec.loader is None or spec.origin != str(site / "packaging" / "__init__.py"):
        raise PreviewFailure("resolver_unavailable")
    module = util.module_from_spec(spec)
    sys.modules["packaging"] = module
    try:
        spec.loader.exec_module(module)
    except BaseException:
        del sys.modules["packaging"]
        raise


def source_boundary_available():
    return callable(admit_declarations) and all(callable(getattr(PublicPyPIPreview, name, None))
                                               for name in ("index", "metadata", "allow_dependency", "lookup"))


def destination_boundary_available():
    return (getattr(ssl, "HAS_SNI", False) and files_available() and all(callable(control) for control in (
        getattr(pypi_preview_http, "_get_verified", None), getattr(socket, "getaddrinfo", None),
        getattr(socket, "socket", None), getattr(ssl.SSLContext, "wrap_socket", None),
        getattr(ssl.SSLSocket, "recv_into", None),
    )))


def _reap(process):
    if process.poll() is None:
        try:
            process.kill()
        except ProcessLookupError:
            pass
    process.wait(timeout=CLEANUP_SECONDS)


def _invoke(installation, directory, *, process_factory, timeout):
    deadline = time.monotonic() + timeout
    process = process_factory(
        [str(installation.executable), "-I", "-S", "-B", str(installation.entry)],
        cwd=directory, env={}, close_fds=True, shell=False,
        stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    try:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise PreviewFailure("resolver_timeout")
        returncode = process.wait(timeout=remaining)
        if time.monotonic() >= deadline:
            raise PreviewFailure("resolver_timeout")
        if returncode != 0:
            raise PreviewFailure("resolver_protocol_error")
    except subprocess.TimeoutExpired:
        raise PreviewFailure("resolver_timeout") from None
    finally:
        # Also runs on cancellation, before the caller can accept any reply.
        try:
            _reap(process)
        except (OSError, subprocess.TimeoutExpired):
            raise PreviewFailure("resolver_protocol_error") from None


def fresh_resolution(declaration_bytes, *, ca_bundle=None, _process_factory=None, _timeout=None):
    """Return validated direct evidence or raise a sanitized PreviewFailure.

    The keyword-only private launch seams are for trusted offline harnesses.
    The worker receives no target path or configurable launch instruction.
    """
    try:
        if not source_boundary_available() or not destination_boundary_available():
            raise PreviewFailure("resolver_boundary_unavailable")
        direct = admit_declarations(declaration_bytes)
        runtime = current_runtime()
        installation = qualify_installation(runtime)
        _bind_packaging(installation)
    except PreviewFailure:
        raise
    except (OSError, ValueError, TypeError, AttributeError, ImportError, RecursionError):
        raise PreviewFailure("resolver_unavailable") from None
    try:
        trust = select_trust(ca_bundle)
        verified_context(trust)
    except (OSError, ValueError, TypeError):
        raise PreviewFailure("resolver_boundary_unavailable") from None
    request = make_request(declaration_bytes, direct, runtime, trust)
    try:
        with tempfile.TemporaryDirectory(prefix="libyears-python-") as scratch:
            directory = Path(scratch)
            write_message(directory / "request.json", request)
            _invoke(installation, directory, process_factory=_process_factory or subprocess.Popen,
                    timeout=WORKER_SECONDS if _timeout is None else min(_timeout, WORKER_SECONDS))
            reply = read_message(directory / "reply.json")
            return decode_reply(reply, request, direct, runtime)
    except PreviewFailure as error:
        raise PreviewFailure(error.reason, runtime) from None
    except (OSError, ValueError, TypeError, AttributeError, ImportError, RecursionError):
        raise PreviewFailure("resolver_protocol_error", runtime) from None
