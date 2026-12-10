"""Transfer the parent's selected verified trust without inheriting settings."""

import os
from pathlib import Path
import ssl

from .registry import _select_tls_context
from .python_preview_protocol import PreviewFailure


def _without_keylog(*, cafile=None):
    # ssl.create_default_context() enables key logging from the environment.
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    if cafile is None:
        context.load_default_certs(ssl.Purpose.SERVER_AUTH)
    else:
        context.load_verify_locations(cafile=cafile)
    return context


def select_trust(ca_bundle):
    if ca_bundle and not Path(ca_bundle).is_file():
        raise PreviewFailure("resolver_boundary_unavailable")
    if not ca_bundle:
        env_file = os.environ.get("SSL_CERT_FILE")
        if env_file and Path(env_file).exists() and not Path(env_file).is_file():
            raise PreviewFailure("resolver_boundary_unavailable")
    context, _, cafile, directories = _select_tls_context(ca_bundle, context_factory=_without_keylog)
    if context.verify_mode != ssl.CERT_REQUIRED or not context.check_hostname or not (cafile or directories):
        raise PreviewFailure("resolver_boundary_unavailable")
    return {"cafile": str(cafile.absolute()) if cafile is not None else None,
            "directories": [str(path.absolute()) for path in directories]}


def _absolute(value):
    return type(value) is str and "\0" not in value and Path(value).is_absolute()


def verified_context(value):
    if type(value) is not dict or value.keys() != {"cafile", "directories"}:
        raise PreviewFailure("resolver_protocol_error")
    cafile, directories = value["cafile"], value["directories"]
    if ((cafile is not None and (not _absolute(cafile) or not Path(cafile).is_file()))
            or type(directories) is not list or not (cafile or directories)
            or any(not _absolute(path) or os.pathsep in path or not Path(path).is_dir() for path in directories)):
        raise PreviewFailure("resolver_protocol_error")
    # Unlike set_default_verify_paths(), this loads only the selected sources.
    # Loading the file itself preserves OpenSSL auxiliary trust information.
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    context.load_verify_locations(cafile=cafile, capath=os.pathsep.join(directories) or None)
    if context.verify_mode != ssl.CERT_REQUIRED or not context.check_hostname:
        raise PreviewFailure("resolver_boundary_unavailable")
    return context
