"""Offline checks for the private Python preview protocol and lifecycle."""

from datetime import datetime, timezone
from importlib import metadata
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

from libyears.model import RegistryFailure, RegistryResult
from libyears.python_preview_protocol import (
    MESSAGE_LIMIT, PreviewFailure, Runtime, TOOL_VERSIONS, admit_declarations, decode_reply,
    files_available, make_request, read_message, read_request, reply_message, write_message,
)
from libyears import python_preview_supervisor as supervisor


RUNTIME = Runtime("3.11.0", "darwin", "arm64", "26.7.3")


def reviewed_tools_available():
    try:
        return all(metadata.version(name) == version for name, version in TOOL_VERSIONS.items())
    except metadata.PackageNotFoundError:
        return False


class ProtocolTests(unittest.TestCase):
    def test_direct_declaration_admission_uses_only_distinct_names_and_numeric_minimums(self):
        admitted = admit_declarations(b"Example_Pkg # comment\r\nOther>=3.4\n")
        self.assertEqual([(item.name, item.minimum) for item in admitted],
                         [("example-pkg", None), ("other", "3.4")])
        for body in (b"", b"# comment\n", b"foo==2", b"foo<2", b"foo>=2.0a1", b"foo[extra]",
                     b"foo\nFoo", b"-r requirements.txt", b"foo @ https://example.com/foo.whl",
                     b"./wheel.whl", b"--extra-index-url foo", b"foo # comment\rbar @ file:///local\n",
                     "foo # comment\u2028bar @ file:///local\n".encode(), b"foo_\n",
                     b"x" * (1024 * 1024 + 1)):
            with self.subTest(body=body[:40]), self.assertRaisesRegex(PreviewFailure, "resolver_source_refused"):
                admit_declarations(body)

    def test_request_rejects_unknown_fields_bad_context_and_malformed_rows(self):
        body = b"thing>=2\n"
        direct = admit_declarations(body)
        request = make_request(body, direct, RUNTIME, {})
        self.assertEqual(read_request(request, RUNTIME), direct)
        for changes in (
            {"path": "/tmp/target"}, {"protocol": True}, {"declaration_sha256": "bad"},
            {"runtime": {**RUNTIME.wire(), "machine": "x86_64"}},
            {"direct": [["thing", None], ["thing", None]]}, {"direct": [["file://local", None]]},
            {"direct": [["THING", None]]}, {"direct": [["thing", ">=3"]]},
        ):
            with self.subTest(changes=changes), self.assertRaisesRegex(PreviewFailure, "resolver_protocol_error"):
                read_request({**request, **changes}, RUNTIME)

    @unittest.skipUnless(files_available(), "requires guarded regular-file opening")
    def test_private_files_reject_duplicates_oversize_and_symlink(self):
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "message.json"
            write_message(path, {"protocol": 1})
            self.assertEqual(read_message(path), {"protocol": 1})
            path.write_bytes(b'{"protocol": 2, "protocol": 1}')
            with self.assertRaises(ValueError):
                read_message(path)
            path.write_bytes(b"x" * (MESSAGE_LIMIT + 1))
            with self.assertRaises(PreviewFailure):
                read_message(path)
            link = path.with_name("link.json")
            link.symlink_to(path)
            with self.assertRaises(PreviewFailure):
                read_message(link)

    def test_preventive_checks_independently_refuse_before_qualification_or_launch(self):
        launch = Mock()
        for name in ("source_boundary_available", "destination_boundary_available"):
            with self.subTest(control=name), patch.object(supervisor, name, return_value=False):
                with patch.object(supervisor, "qualify_installation") as qualify:
                    with self.assertRaisesRegex(PreviewFailure, "resolver_boundary_unavailable"):
                        supervisor.fresh_resolution(b"pandas", _process_factory=launch)
                    qualify.assert_not_called()
        launch.assert_not_called()

    def test_source_and_unqualified_installation_refuse_before_trust_or_launch(self):
        launch = Mock()
        with (patch.object(supervisor, "select_trust") as trust,
              patch.object(supervisor, "destination_boundary_available", return_value=True),
              patch.object(supervisor, "qualify_installation",
                           side_effect=PreviewFailure("resolver_unavailable")) as qualified):
            with self.assertRaisesRegex(PreviewFailure, "resolver_source_refused"):
                supervisor.fresh_resolution(b"pandas @ file:///tmp/pkg", _process_factory=launch)
            qualified.assert_not_called()
            with self.assertRaisesRegex(PreviewFailure, "resolver_unavailable"):
                supervisor.fresh_resolution(b"pandas", _process_factory=launch)
            trust.assert_not_called()
        launch.assert_not_called()

    def test_preview_trust_does_not_open_ambient_keylog(self):
        import ssl
        from libyears import python_preview_trust
        with patch.dict(os.environ, {"SSLKEYLOGFILE": "/not/used"}), patch.object(
            ssl.SSLContext, "keylog_filename", new_callable=unittest.mock.PropertyMock
        ) as keylog:
            context = python_preview_trust._without_keylog()
        self.assertTrue(context.check_hostname)
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)
        keylog.assert_not_called()

    def test_unqualified_platform_refuses_before_import_or_metadata_discovery(self):
        with patch.object(supervisor.metadata.Distribution, "discover") as discover:
            with self.assertRaisesRegex(PreviewFailure, "resolver_unavailable"):
                supervisor.qualify_installation(Runtime("3.11.0", "linux", "x86_64", ""))
            discover.assert_not_called()

    def test_unsupported_scope_failure_reply_cannot_include_partial_rows(self):
        runtime = RUNTIME
        body = b"thing"
        direct = admit_declarations(body)
        request = make_request(body, direct, runtime, {})
        with self.assertRaisesRegex(PreviewFailure, "resolver_source_refused"):
            decode_reply({"protocol": 1, "reason": "resolver_source_refused"}, request, direct, runtime)
        with self.assertRaisesRegex(PreviewFailure, "resolver_protocol_error"):
            decode_reply({"protocol": 1, "reason": "resolver_source_refused", "rows": []}, request, direct, runtime)

    @unittest.skipUnless(os.name == "posix", "requires POSIX process status")
    def test_overdue_child_is_killed_and_reaped(self):
        children = []
        with tempfile.TemporaryDirectory() as scratch:
            directory = Path(scratch)
            entry = directory / "blocked.py"
            entry.write_text("import time\ntime.sleep(60)\n")

            def launch(*args, **kwargs):
                self.assertEqual(kwargs["env"], {})
                process = subprocess.Popen(*args, **kwargs)
                children.append(process)
                return process

            with self.assertRaisesRegex(PreviewFailure, "resolver_timeout"):
                supervisor._invoke(supervisor.Installation(Path(sys.executable), entry), directory,
                                   process_factory=launch, timeout=0.15)
        self.assertEqual(children[0].returncode, -signal.SIGKILL)
        with self.assertRaises(ChildProcessError):
            os.waitpid(children[0].pid, os.WNOHANG)

    def test_keyboard_interrupt_reaps_child_before_return(self):
        process = Mock()
        process.wait.side_effect = [KeyboardInterrupt, -9]
        process.poll.return_value = None
        with self.assertRaises(KeyboardInterrupt):
            supervisor._invoke(supervisor.Installation(Path(sys.executable), Path("worker.py")),
                               Path("."), process_factory=Mock(return_value=process), timeout=1)
        process.kill.assert_called_once_with()
        self.assertEqual(process.wait.call_count, 2)


@unittest.skipUnless(reviewed_tools_available(), "requires the separately verified T003 tooling")
class ReplyTests(unittest.TestCase):
    def test_unrepresentable_comparator_version_stays_local_to_its_row(self):
        from libyears.pypi import release_dates
        body = b"thing\nother\n"
        direct = admit_declarations(body)
        request = make_request(body, direct, RUNTIME, {})
        row = release_dates("thing", "1", b'{"releases":{"1":[{"upload_time":"2024-01-01T00:00:00Z"}],'
                            b'"invalid version":[{"upload_time":"2025-01-01T00:00:00Z"}]}}')
        date = datetime(2025, 1, 1, tzinfo=timezone.utc)
        response = reply_message(
            request, [row, RegistryResult("other", "1", date, "1", date)],
            {"index": 2, "sidecar": 2, "age": 2}, {},
        )
        result = decode_reply(response, request, direct, RUNTIME)
        self.assertEqual(result.rows[0], RegistryFailure("thing", "1", "invalid_registry_response"))
        self.assertIsInstance(result.rows[1], RegistryResult)

    def test_reply_binds_rows_dates_minimums_runtime_and_manifest(self):
        body = b"thing>=2\nother\n"
        direct = admit_declarations(body)
        request = make_request(body, direct, RUNTIME, {})
        date = datetime(2025, 1, 1, tzinfo=timezone.utc)
        response = reply_message(
            request, [RegistryResult("thing", "2.0", date, "2.0", date),
                      RegistryFailure("other", "1", "release_date_missing", "private details")],
            {"index": 4, "sidecar": 5, "age": 2}, {"legacy_license_file": 1},
        )
        result = decode_reply(response, request, direct, RUNTIME)
        self.assertEqual(result.rows[1], RegistryFailure("other", "1", "release_date_missing"))
        # Counts describe observed effects, independent of row acceptance.
        for counts in ({"index": 0, "sidecar": 0, "age": 0},
                       {"index": 500, "sidecar": 700, "age": 3}):
            self.assertEqual(decode_reply({**response, "request_counts": counts},
                                          request, direct, RUNTIME).rows, result.rows)
        first, second = response["rows"]
        for changes in (
            {"rows": [first]}, {"rows": [first, first]}, {"rows": [first, {**second, "name": "transitive"}]},
            {"rows": [{**first, "version": "1"}, second]}, {"rows": [{**first, "version": "2rc1"}, second]},
            {"rows": [{**first, "used_date": "yesterday"}, second]},
            {"rows": [{**first, "used_date": "2025-01-01T00:00:01Z"}, second]},
            {"rows": [first, {**second, "reason": "off-policy: extra details"}]},
            {"rows": [first, {**second, "used_date": None}]},
            {"declaration_sha256": "0" * 64}, {"runtime": {**RUNTIME.wire(), "packaging": "25.0"}},
            {"request_counts": {"index": 4, "sidecar": 5, "age": -1}}, {"diagnostics": {"raw": 1}},
        ):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                decode_reply({**response, **changes}, request, direct, RUNTIME)


class FixtureReader:
    def __init__(self, packages):
        self.packages = packages
        self.dns = []
        self.sidecars = []
        self.ages = []
        self.admitted = set()

    def index(self, name):
        self.dns.append(name)
        return [row for row, _ in self.packages[name]]

    def metadata(self, name, filename):
        self.sidecars.append(filename)
        body, = [body for row, body in self.packages[name] if row["filename"] == filename]
        return body

    def allow_dependency(self, name):
        self.admitted.add(name)

    def lookup(self, name, version):
        self.ages.append(name)
        return RegistryFailure(name, version, "release_date_missing")


def wheel(name, version, *fields, tag="py3-none-any", **index_fields):
    filename = f"{name}-{version}-{tag}.whl"
    body = "\n".join(("Metadata-Version: 2.3", f"Name: {name}", f"Version: {version}", *fields, "", ""))
    return {"filename": filename, "core-metadata": {"sha256": "fixture"}, **index_fields}, body.encode()


@unittest.skipUnless(reviewed_tools_available(), "requires the separately verified T003 tooling")
class ResolverTests(unittest.TestCase):
    def resolve(self, packages, direct):
        from libyears.python_preview_resolver import resolve_direct
        reader = FixtureReader(packages)
        rows, diagnostics = resolve_direct(reader, admit_declarations(direct))
        return reader, rows, diagnostics

    def test_transitive_constraint_and_marker_choose_direct_version_without_extra_age_rows(self):
        reader, rows, diagnostics = self.resolve({
            "app": [wheel("app", "1", "Requires-Dist: dep<2",
                          'Requires-Dist: forbidden @ file:///bad ; extra == "other"')],
            "dep": [wheel("dep", "2"), wheel("dep", "1", "License-File: ignored")],
        }, b"dep\napp\n")
        self.assertEqual([(row.name, row.used_version) for row in rows], [("dep", "1"), ("app", "1")])
        self.assertEqual(reader.admitted, {"dep"})
        self.assertEqual(diagnostics, {"legacy_license_file": 1})

        reader, rows, _ = self.resolve({
            "app": [wheel("app", "1", "Requires-Dist: dep<2")], "dep": [wheel("dep", "1")],
        }, b"app")
        self.assertEqual(reader.dns, ["app", "dep"])
        self.assertEqual(reader.ages, ["app"])
        self.assertEqual([row.name for row in rows], ["app"])

    def test_incompatible_wheels_python_constraints_and_excluded_release_forms(self):
        reader, rows, diagnostics = self.resolve({"app": [
            wheel("app", "10", tag="cp310-cp310-win_amd64"),
            wheel("app", "9", **{"requires-python": "definitely invalid"}),
            wheel("app", "8", "Requires-Python: >=99"),
            wheel("app", "7", **{"requires-python": ">=99"}),
            wheel("app", "6", yanked=True),
            wheel("app", "5", yanked=""),
            wheel("app", "5rc1"),
            wheel("app", "4"),
        ]}, b"app")
        self.assertEqual(reader.sidecars, ["app-8-py3-none-any.whl", "app-4-py3-none-any.whl"])
        self.assertEqual(rows[0].used_version, "4")
        self.assertEqual(diagnostics, {"invalid_index_requires_python": 1})

    def test_invalid_dependency_or_unknown_field_cannot_admit_a_candidate(self):
        from libyears.python_preview_resolver import resolve_direct
        from resolvelib import ResolutionImpossible

        for value in ("Requires-Dist: &invalid", "Unknown-Field: content", "Version: invalid"):
            with self.subTest(header=value):
                reader = FixtureReader({"app": [wheel("app", "1", value, "License-File: ignored")]})
                with self.assertRaises(ResolutionImpossible):
                    resolve_direct(reader, admit_declarations(b"app"))
                self.assertEqual(reader.ages, [])
                self.assertEqual(reader.admitted, set())

    def test_active_reference_or_extra_is_terminal_before_effects_for_new_names(self):
        from libyears.pypi_preview_http import SourceRefused
        from libyears.python_preview_resolver import resolve_direct

        for requirement in ("evil @ file:///tmp/wheel.whl", "evil @ https://other.test/wheel.whl", "evil[extra]"):
            with self.subTest(requirement=requirement):
                reader = FixtureReader({"app": [wheel("app", "1", "Requires-Dist: good",
                                                     f"Requires-Dist: {requirement}")]})
                with self.assertRaises(SourceRefused):
                    resolve_direct(reader, admit_declarations(b"app"))
                self.assertEqual(reader.dns, ["app"])
                self.assertEqual(reader.admitted, set())


    def test_unknown_yank_shape_is_not_assumed_unyanked(self):
        from libyears.pypi_preview_http import ResponseError
        from libyears.python_preview_resolver import resolve_direct
        reader = FixtureReader({"app": [wheel("app", "1", yanked=None)]})
        with self.assertRaises(ResponseError):
            resolve_direct(reader, admit_declarations(b"app"))
        self.assertEqual(reader.sidecars, [])
