"""Direct, bounded HTTPS for the public PyPI preview."""

import io
import ipaddress
import re
import socket
import ssl
from time import monotonic

TIMEOUT = 12
HEADER_BYTES = 64 * 1024
HEADER_FIELDS = 100
# Older supported ipaddress versions classify some special-purpose ranges as
# global. Exclude these ranges along with mapped and transition addresses.
_SPECIAL_USE = tuple(map(ipaddress.ip_network, (
    "192.0.0.0/24", "192.88.99.0/24", "64:ff9b::/96", "64:ff9b:1::/48",
    "2001::/23", "3fff::/20",
)))
_TOKEN = re.compile(rb"[!#$%&'*+.^_`|~0-9A-Za-z-]+")


class PreviewStopped(ValueError):
    """A terminal preview refusal."""


class SourceRefused(PreviewStopped):
    """A source was rejected before contacting its destination."""


class ResponseError(ValueError):
    """An attempted retrieval could not produce usable evidence."""

    def __init__(self, reason, *, status=None):
        super().__init__(reason)
        self.status = status


def _remaining(deadline):
    remaining = deadline - monotonic()
    if remaining <= 0:
        raise ResponseError("request timed out")
    return remaining


def _public_addresses(host):
    answers = socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM, proto=socket.IPPROTO_TCP)
    if not answers:
        raise ResponseError("no DNS answer")
    for family, kind, protocol, _, peer in answers:
        try:
            address = ipaddress.ip_address(peer[0])
            valid_family = (
                (family == socket.AF_INET and address.version == 4 and len(peer) == 2)
                or (family == socket.AF_INET6 and address.version == 6 and peer[2:] == (0, 0))
            )
            if address.version == 6 and (
                address.scope_id or address.ipv4_mapped or address.sixtofour
            ):
                valid_family = False
            if (not valid_family or kind != socket.SOCK_STREAM or protocol != socket.IPPROTO_TCP
                    or peer[1] != 443 or not address.is_global or address.is_multicast
                    or address.is_reserved or getattr(address, "is_site_local", False)
                    or any(address in network for network in _SPECIAL_USE)):
                raise ValueError
        except (IndexError, TypeError, ValueError):
            raise PreviewStopped("DNS answer is outside the public peer policy") from None
    return answers[0]


class _TimedReader(io.RawIOBase):
    def __init__(self, stream, deadline):
        self.stream = stream
        self.deadline = deadline

    def readable(self):
        return True

    def readinto(self, buffer):
        self.stream.settimeout(_remaining(self.deadline))
        return self.stream.recv_into(buffer)


def _line(stream, limit):
    if limit < 2:
        raise ResponseError("oversized HTTP framing")
    line = stream.readline(limit + 1)
    if len(line) > limit or not line.endswith(b"\r\n"):
        raise ResponseError("invalid or oversized HTTP framing")
    return line[:-2]


def _headers(stream):
    line = _line(stream, HEADER_BYTES)
    match = re.fullmatch(rb"HTTP/1\.[01] ([1-5][0-9]{2})(?: [\x20-\x7e]*)?", line)
    if not match:
        raise ResponseError("invalid HTTP status")
    status = int(match[1])
    if 300 <= status < 400:
        raise PreviewStopped("HTTP redirect refused")
    if status == 429:
        raise PreviewStopped("HTTP rate limit")
    if status != 200:
        raise ResponseError("unexpected HTTP status", status=status)

    remaining = HEADER_BYTES - len(line) - 2
    headers = {}
    for _ in range(HEADER_FIELDS + 1):
        line = _line(stream, remaining)
        if not line:
            return headers
        remaining -= len(line) + 2
        name, separator, value = line.partition(b":")
        if (not separator or not _TOKEN.fullmatch(name)
                or any(byte < 32 and byte != 9 or byte == 127 for byte in value)):
            raise ResponseError("invalid HTTP header")
        headers.setdefault(name.lower(), []).append(value.strip().lower())
    raise ResponseError("too many HTTP headers")


def _read_exact(stream, size):
    value = stream.read(size)
    if len(value) != size:
        raise ResponseError("truncated HTTP body")
    return value


def _body(stream, headers, allowed_types, limit):
    types = headers.get(b"content-type", [])
    if len(types) != 1 or types[0].partition(b";")[0].strip() not in allowed_types:
        raise ResponseError("unsupported response media type")
    lengths = headers.get(b"content-length", [])
    transfer = headers.get(b"transfer-encoding", [])
    if (headers.get(b"content-encoding", [b"identity"]) != [b"identity"]
            or b"trailer" in headers or len(lengths) > 1
            or (transfer and (transfer != [b"chunked"] or lengths))):
        raise ResponseError("unsupported HTTP body framing")

    if lengths:
        if not re.fullmatch(rb"[0-9]{1,10}", lengths[0]):
            raise ResponseError("invalid content length")
        size = int(lengths[0])
        if size > limit:
            raise ResponseError("response too large")
        return _read_exact(stream, size)
    if not transfer:
        raise ResponseError("missing HTTP body framing")

    body = bytearray()
    framing_left = HEADER_BYTES
    while True:
        line = _line(stream, min(18, framing_left))
        framing_left -= len(line) + 2
        if not re.fullmatch(rb"[0-9A-Fa-f]{1,16}", line):
            raise ResponseError("invalid chunk size")
        size = int(line, 16)
        if not size:
            if _line(stream, 2):
                raise ResponseError("HTTP trailers refused")
            return bytes(body)
        if size > limit - len(body):
            raise ResponseError("response too large")
        body.extend(_read_exact(stream, size))
        if _read_exact(stream, 2) != b"\r\n":
            raise ResponseError("invalid chunk delimiter")


def _get_verified(host, path, *, context, accept, allowed_types, limit, on_request):
    """Request an already admitted fixed endpoint with no alternate dial path."""
    if context.verify_mode != ssl.CERT_REQUIRED or not context.check_hostname:
        raise PreviewStopped("verified hostname TLS unavailable")
    deadline = monotonic() + TIMEOUT
    try:
        # System DNS can block. The worker supervisor owns the hard lifetime
        # limit. Charge DNS time here and decline to dial if the budget elapsed.
        family, kind, protocol, _, peer = _public_addresses(host)
        remaining = _remaining(deadline)
        with socket.socket(family, kind, protocol) as raw:
            raw.settimeout(remaining)
            raw.connect(peer)
            connected = raw.getpeername()
            if (ipaddress.ip_address(connected[0]) != ipaddress.ip_address(peer[0])
                    or connected[1:] != peer[1:]):
                raise PreviewStopped("connected peer differs from checked DNS answer")
            raw.settimeout(_remaining(deadline))
            try:
                verified = context.wrap_socket(raw, server_hostname=host)
            except ssl.SSLError:
                raise PreviewStopped("verified TLS failed") from None
            with verified as stream:
                stream.settimeout(_remaining(deadline))
                request = (
                    f"GET {path} HTTP/1.1\r\nHost: {host}\r\nAccept: {accept}\r\n"
                    "Accept-Encoding: identity\r\nConnection: close\r\nUser-Agent: libyears\r\n\r\n"
                ).encode("ascii")
                on_request()
                stream.sendall(request)
                with io.BufferedReader(_TimedReader(stream, deadline)) as response:
                    body = _body(response, _headers(response), allowed_types, limit)
                    _remaining(deadline)
                    return body
    except TimeoutError:
        raise ResponseError("request timed out") from None
    except OSError:
        raise ResponseError("network request failed") from None
