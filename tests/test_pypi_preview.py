"""Offline effects through the real PyPI preview boundary."""

from collections import deque
from io import BytesIO
import hashlib
import json
import socket
import ssl
from unittest import TestCase
from unittest.mock import patch

from libyears import pypi_preview as preview
from libyears import pypi_preview_http as http


PUBLIC = "151.101.0.223"
HOST = "files.pythonhosted.org"
WHEEL = "example_pkg-1.0-py3-none-any.whl"
ARTIFACT = "https://" + HOST + "/packages/12/34/" + "a" * 60 + "/" + WHEEL
METADATA = b"Metadata-Version: 2.5\nName: Example.Pkg\nVersion: 1.0\n\n"
SIMPLE_TYPE = "application/vnd.pypi.simple.v1+json"


def index(*, url=ARTIFACT, body=METADATA, **changes):
    row = dict(filename=WHEEL, url=url)
    row["core-metadata"] = {"sha256": hashlib.sha256(body).hexdigest()}
    row.update(changes)
    return json.dumps({"name": "example-pkg", "meta": {"api-version": "1.4"}, "files": [row]}).encode()


def response(body=b"", media=SIMPLE_TYPE, *, status=200, framing=None):
    if framing is None:
        framing = f"Content-Length: {len(body)}"
    return f"HTTP/1.1 {status} Test\r\nContent-Type: {media}\r\n{framing}\r\n\r\n".encode() + body


class OfflineWire:
    verify_mode = ssl.CERT_REQUIRED
    check_hostname = True

    def __init__(self):
        self.events = []
        self.responses = deque()
        self.answers = [self.answer(PUBLIC)]
        self.peer = (PUBLIC, 443)
        self.tls_failure = None

    @staticmethod
    def answer(ip):
        return socket.AF_INET, socket.SOCK_STREAM, socket.IPPROTO_TCP, "", (ip, 443)

    def dns(self, host, port, **options):
        self.events.append(("dns", host, port, options))
        return self.answers

    def socket(self, *args):
        self.events.append(("socket", args))
        return self

    def connect(self, peer):
        self.events.append(("dial", peer))

    def getpeername(self):
        self.events.append(("peer", self.peer))
        return self.peer

    def wrap_socket(self, raw, *, server_hostname):
        self.events.append(("tls", server_hostname))
        if self.tls_failure is not None:
            raise self.tls_failure
        return self

    def settimeout(self, seconds):
        if not 0 < seconds <= http.TIMEOUT:
            raise AssertionError("timeout outside established request limits")

    def sendall(self, request):
        self.events.append(("http", request))
        self.incoming = self.responses.popleft()
        if isinstance(self.incoming, bytes):
            self.incoming = BytesIO(self.incoming)

    def recv_into(self, buffer):
        if isinstance(self.incoming, Exception):
            raise self.incoming
        return self.incoming.readinto(buffer)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


class PublicPyPIPreviewTests(TestCase):
    def setUp(self):
        self.wire = OfflineWire()
        dns = patch.object(http.socket, "getaddrinfo", self.wire.dns)
        dial = patch.object(http.socket, "socket", self.wire.socket)
        self.addCleanup(dns.stop)
        self.addCleanup(dial.stop)
        dns.start()
        dial.start()

    def reader(self):
        return preview.PublicPyPIPreview(["Example_Pkg"], context=self.wire)

    def test_named_index_sidecar_and_direct_age_follow_verified_path(self):
        dates = b'{"info":{"name":"Example.Pkg"},"releases":{"1.0":[{"upload_time":"2024-01-01T00:00:00Z"}]}}'
        self.wire.responses.extend((
            response(index()), response(METADATA, "binary/octet-stream"),
            response(dates, "application/json"),
        ))
        reader = self.reader()
        self.assertEqual(reader.index("example-pkg")[0]["filename"], WHEEL)
        self.assertEqual(reader.metadata("example-pkg", WHEEL), METADATA)
        result = reader.lookup("example-pkg", "1.0")
        self.assertEqual((result.used_version, result.latest_stable_version), ("1.0", "1.0"))
        reader.index("example-pkg")
        reader.metadata("example-pkg", WHEEL)
        reader.lookup("example-pkg", "1.0")
        self.assertEqual(reader.request_counts, {"index": 1, "sidecar": 1, "age": 1})
        expected = (
            ("pypi.org", "/simple/example-pkg/"),
            (HOST, ARTIFACT.removeprefix("https://" + HOST) + ".metadata"),
            ("pypi.org", "/pypi/example-pkg/json"),
        )
        for offset, (host, path) in enumerate(expected):
            events = self.wire.events[offset * 6:offset * 6 + 6]
            self.assertEqual([event[0] for event in events], ["dns", "socket", "dial", "peer", "tls", "http"])
            self.assertEqual(events[0][1:3], (host, 443))
            self.assertEqual(events[2:5], [("dial", (PUBLIC, 443)), ("peer", (PUBLIC, 443)), ("tls", host)])
            self.assertTrue(events[5][1].startswith(f"GET {path} HTTP/1.1\r\nHost: {host}\r\n".encode()))

    def test_unsupported_sources_and_unadmitted_name_never_reach_dns_or_open(self):
        operations = (
            lambda: preview.PublicPyPIPreview(["file:///tmp/dependency"], context=self.wire),
            lambda: self.reader().allow_dependency("other @ https://example.org/other.whl"),
            lambda: self.reader().index("other"),
            lambda: self.reader().metadata("example-pkg", "../local.whl"),
            lambda: self.reader().metadata("example-pkg", WHEEL),
        )
        for operation in operations:
            with self.subTest(operation=operation), patch("builtins.open") as opened:
                with self.assertRaises(http.SourceRefused):
                    operation()
                opened.assert_not_called()
                self.assertEqual(self.wire.events, [])

    def test_transitive_name_is_not_allowed_to_request_age(self):
        reader = self.reader()
        reader.allow_dependency("other")
        self.wire.responses.append(response(b'{"name":"other","meta":{"api-version":"1.4"},"files":[]}'))
        self.assertEqual(reader.index("other"), [])
        events = self.wire.events.copy()
        with self.assertRaises(http.SourceRefused):
            reader.lookup("other", "1.0")
        self.assertEqual(self.wire.events, events)

    def test_wrong_role_and_other_artifact_urls_never_reach_dns(self):
        for url in (
            "https://pypi.org/simple/example-pkg/", "https://example.org/wheel",
            "https://127.0.0.1/wheel", "file:///tmp/example.whl",
            ARTIFACT.replace("https:", "http:"), ARTIFACT + "?token=x",
            ARTIFACT.replace(HOST, HOST + ":444"), ARTIFACT + ".metadata",
            ARTIFACT.replace(HOST, HOST + "@example.org"),
            ARTIFACT.replace(HOST, HOST + ".example.org"),
            ARTIFACT.replace(WHEEL, "other-1.0-py3-none-any.whl"),
        ):
            with self.subTest(url=url):
                reader = self.reader()
                self.wire.responses.append(response(index(url=url)))
                reader.index("example-pkg")
                events = self.wire.events.copy()
                with self.assertRaises(http.SourceRefused):
                    reader.metadata("example-pkg", WHEEL)
                with self.assertRaises(http.SourceRefused):
                    reader.lookup("example-pkg", "1.0")
                self.assertEqual(self.wire.events, events)

    def test_invalid_or_conflicting_digest_stops_before_contact(self):
        for value in (False, {"sha256": "BAD"}, {"sha256": "b" * 64}):
            with self.subTest(value=value):
                reader = self.reader()
                self.wire.responses.append(response(index(**{"data-dist-info-metadata": value})))
                reader.index("example-pkg")
                events = self.wire.events.copy()
                with self.assertRaises(http.SourceRefused):
                    reader.metadata("example-pkg", WHEEL)
                self.assertEqual(self.wire.events, events)

    def test_digest_precedes_parsing_and_identity_must_match(self):
        for sent, bound, reason in (
            (b"not metadata", METADATA, "digest mismatch"),
            (b"From bogus mailbox envelope\n" + METADATA, None, "framing"),
            (METADATA.replace(b"1.0", b"2.0"), None, "identity mismatch"),
            (METADATA.replace(b"Example.Pkg", b"Other"), None, "identity mismatch"),
            (METADATA.replace(b"Name:", b"Name: Other\nName:"), None, "identity mismatch"),
            (METADATA.replace(b"Example.Pkg", b"=?ascii?B?RXhhbXBsZS5Qa2c=?="), None, "identity mismatch"),
            (METADATA.replace(b"1.0", b"=?ascii?B?MS4w?="), None, "identity mismatch"),
        ):
            with self.subTest(reason=reason):
                reader = self.reader()
                self.wire.responses.extend((
                    response(index(body=bound or sent)), response(sent, "text/plain"),
                ))
                reader.index("example-pkg")
                with self.assertRaisesRegex(http.ResponseError, reason):
                    reader.metadata("example-pkg", WHEEL)
                self.assertEqual(reader.request_counts["sidecar"], 1)

    def test_private_dns_answer_in_a_mixed_set_refuses_before_dial(self):
        for ip in ("127.0.0.1", "10.0.0.1", "224.0.0.1", "100.64.0.1", "192.0.0.8", "192.88.99.1"):
            with self.subTest(ip=ip):
                self.wire.events.clear()
                self.wire.answers = [self.wire.answer(PUBLIC), self.wire.answer(ip)]
                with self.assertRaisesRegex(http.PreviewStopped, "DNS answer"):
                    self.reader().index("example-pkg")
                self.assertEqual([entry[0] for entry in self.wire.events], ["dns"])

    def test_changed_connected_peer_and_tls_failure_never_send_http(self):
        self.wire.peer = ("1.1.1.1", 443)
        with self.assertRaisesRegex(http.PreviewStopped, "connected peer"):
            self.reader().index("example-pkg")
        self.assertEqual([event[0] for event in self.wire.events], ["dns", "socket", "dial", "peer"])
        self.wire.events.clear()
        self.wire.peer = (PUBLIC, 443)
        self.wire.tls_failure = ssl.SSLCertVerificationError("synthetic hostname mismatch")
        reader = self.reader()
        with self.assertRaisesRegex(http.PreviewStopped, "verified TLS"):
            reader.index("example-pkg")
        self.assertEqual([event[0] for event in self.wire.events], ["dns", "socket", "dial", "peer", "tls"])
        self.assertEqual(reader.request_counts["index"], 0)

    def test_context_without_hostname_verification_never_reaches_dns(self):
        self.wire.check_hostname = False
        with self.assertRaisesRegex(http.PreviewStopped, "hostname TLS"):
            self.reader().index("example-pkg")
        self.assertEqual(self.wire.events, [])

    def test_redirect_and_rate_limit_stop_future_requests_even_during_age_lookup(self):
        for status, reason in ((302, "redirect"), (429, "rate limit")):
            with self.subTest(status=status):
                reader = self.reader()
                self.wire.responses.append(response(status=status, framing="Location: https://example.org/"))
                with self.assertRaisesRegex(http.PreviewStopped, reason):
                    reader.lookup("example-pkg", "1.0")
                events = self.wire.events.copy()
                with self.assertRaisesRegex(http.PreviewStopped, reason):
                    reader.index("example-pkg")
                self.assertEqual(self.wire.events, events)
                self.assertEqual(reader.request_counts["age"], 1)

    def test_wire_bounds_media_framing_and_no_automatic_retry(self):
        fixtures = (
            (response(index(), "binary/octet-stream"), "media type"),
            (response(framing=f"Content-Length: {preview.JSON_LIMIT + 1}"), "too large"),
            (response(b"abc", framing="Content-Length: 4"), "truncated"),
            (response(b"abc", framing="Content-Length: 3\r\nContent-Length: 3"), "framing"),
            (response(b"0\r\nX-Trailer: x\r\n", framing="Transfer-Encoding: chunked"), "framing"),
            (response(b"1\r\nxNO", framing="Transfer-Encoding: chunked"), "delimiter"),
            (response(framing="X-Unframed: yes"), "missing HTTP body framing"),
            (TimeoutError(), "timed out"),
        )
        for wire, reason in fixtures:
            with self.subTest(reason=reason):
                reader = self.reader()
                self.wire.responses.append(wire)
                with self.assertRaisesRegex(http.ResponseError, reason):
                    reader.index("example-pkg")
                events = self.wire.events.copy()
                with self.assertRaisesRegex(http.ResponseError, "unavailable for replay"):
                    reader.index("example-pkg")
                self.assertEqual(self.wire.events, events)

    def test_chunked_response_and_per_row_age_failure(self):
        body = index()
        chunks = f"{len(body):x}\r\n".encode() + body + b"\r\n0\r\n\r\n"
        self.wire.responses.extend((
            response(chunks, framing="Transfer-Encoding: chunked"),
            response(status=404),
        ))
        reader = self.reader()
        self.assertEqual(reader.index("example-pkg")[0]["filename"], WHEEL)
        self.assertEqual(reader.lookup("example-pkg", "1.0").reason, "package_not_found")
        self.assertEqual(reader.index("example-pkg")[0]["filename"], WHEEL)


    def test_age_response_project_identity_is_required(self):
        self.wire.responses.append(response(b'{"info":{"name":"other"},"releases":{}}', "application/json"))
        result = self.reader().lookup("example-pkg", "1.0")
        self.assertEqual(result.reason, "invalid_registry_response")
        self.assertIn("identity mismatch", result.diagnostic)

    def test_sidecar_has_its_own_body_limit(self):
        self.wire.responses.extend((
            response(index()),
            response(media="binary/octet-stream", framing=f"Content-Length: {preview.SIDECAR_LIMIT + 1}"),
        ))
        reader = self.reader()
        reader.index("example-pkg")
        with self.assertRaisesRegex(http.ResponseError, "too large"):
            reader.metadata("example-pkg", WHEEL)

    def test_eviction_does_not_trigger_repeat_requests(self):
        self.wire.responses.extend((response(index()), response(b'{"releases":{}}', "application/json")))
        reader = self.reader()
        with patch.object(preview, "CACHE_LIMIT", len(index()) + 300):
            reader.index("example-pkg")
            reader.lookup("example-pkg", "1.0")
            with self.assertRaisesRegex(http.ResponseError, "unavailable for replay"):
                reader.index("example-pkg")
        self.assertEqual(reader.request_counts, {"index": 1, "sidecar": 0, "age": 1})

    def test_request_deadline_is_not_reset_on_response_read(self):
        self.wire.responses.append(response(index()))
        clock = iter((0, 1, 2, 3, http.TIMEOUT))
        with patch.object(http, "monotonic", lambda: next(clock)):
            with self.assertRaisesRegex(http.ResponseError, "timed out"):
                self.reader().index("example-pkg")
        self.assertEqual(self.wire.events[-1][0], "http")


    def test_age_refuses_ambiguous_json(self):
        bodies = (
            b'{"info":{"name":"other"},"info":{"name":"example-pkg"},"releases":{}}',
            b'{"info":{"name":"example-pkg"},"releases":{},"releases":{}}',
            b'{"info":{"name":"example-pkg"},"releases":{"1.0":[],"1.0":[]}}',
        )
        for body in bodies:
            with self.subTest(body=body):
                self.wire.responses.append(response(body, "application/json"))
                self.assertEqual(self.reader().lookup("example-pkg", "1.0").reason, "invalid_registry_response")


    def test_special_use_ipv6_answers_refuse_before_dial(self):
        for ip in ("3fff::1", "::ffff:8.8.8.8", "64:ff9b::808:808", "2002:808:808::1", "ff02::1"):
            with self.subTest(ip=ip):
                self.wire.events.clear()
                self.wire.answers = [(socket.AF_INET6, socket.SOCK_STREAM, socket.IPPROTO_TCP, "",
                                      (ip, 443, 0, 0))]
                with self.assertRaisesRegex(http.PreviewStopped, "DNS answer"):
                    self.reader().index("example-pkg")
                self.assertEqual([entry[0] for entry in self.wire.events], ["dns"])

    def test_expired_dns_answer_never_opens_a_socket(self):
        clock = iter((0, http.TIMEOUT))
        with patch.object(http, "monotonic", lambda: next(clock)):
            with self.assertRaisesRegex(http.ResponseError, "timed out"):
                self.reader().index("example-pkg")
        self.assertEqual([entry[0] for entry in self.wire.events], ["dns"])


    def test_tls_eof_after_http_send_is_a_row_local_age_failure(self):
        self.wire.responses.extend((ssl.SSLEOFError(), response(index())))
        reader = self.reader()
        self.assertEqual(reader.lookup("example-pkg", "1.0").reason, "registry_error")
        self.assertEqual(reader.index("example-pkg")[0]["filename"], WHEEL)
        self.assertEqual(reader.request_counts, {"index": 1, "sidecar": 0, "age": 1})
