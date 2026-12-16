"""Static precedence and use of validated direct facts in the ordinary scanner."""

from datetime import datetime, timezone
import hashlib
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from libyears.model import RegistryFailure, RegistryResult
from libyears.output import format_human, format_json
from libyears.python_preview_protocol import Preview, PreviewEvidence, PreviewFailure, Runtime
from libyears.scan import scan_mixed_repository
from libyears.snapshot import parse_snapshot_text


RUNTIME = Runtime("3.11.0", "darwin", "arm64", "26.7.3")
DATE = datetime(2024, 1, 1, tzinfo=timezone.utc)


def success(name, version):
    return RegistryResult(name, version, DATE, version, DATE)


class PreviewScanTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory())).resolve()
        self.path = self.root / "requirements.txt"
        self.lookup = Mock(side_effect=success)

    def scan(self, **options):
        return scan_mixed_repository(self.root, pypi_lookup=self.lookup, npm_lookup=success, **options)

    def reply(self, *rows):
        return Preview(hashlib.sha256(self.path.read_bytes()).hexdigest(), RUNTIME, rows, {}, {})

    def test_exact_pin_even_on_registry_failure_or_conflict_suppresses_all_probes(self):
        with patch("libyears.scan.fresh_resolution") as attempt:
            for exact in ("alpha==1\n", "alpha==1\nAlpha==2\n"):
                for result in (success("alpha", "1"), RegistryFailure("alpha", "1", "release_date_missing")):
                    with self.subTest(exact=exact, result=result):
                        self.lookup.side_effect = None
                        self.lookup.return_value = result
                        self.path.write_text(exact + "beta\n")
                        report = self.scan()
                        self.assertEqual(report.fresh_resolution_preview, PreviewEvidence())
                        self.assertEqual(report.by_ecosystem["pypi"].dependencies_discovered, 2)
            attempt.assert_not_called()

    def test_disabled_absent_empty_and_all_explicit_snapshot_outcomes_suppress(self):
        with patch("libyears.scan.fresh_resolution") as attempt:
            self.assertEqual(self.scan().fresh_resolution_preview, PreviewEvidence())
            self.path.write_text("# nothing to resolve\n")
            self.assertEqual(self.scan().fresh_resolution_preview, PreviewEvidence())
            self.path.write_text("beta>=2\nalpha\n")
            self.assertEqual(self.scan(no_python_resolution=True).fresh_resolution_preview, PreviewEvidence())
            for body, measured in (("", 0), ("beta==1", 0), ("alpha==1", 1), ("alpha==1\nbeta==2", 2)):
                with self.subTest(snapshot=body):
                    report = self.scan(snapshot=parse_snapshot_text(body))
                    self.assertEqual(report.fresh_resolution_preview, PreviewEvidence())
                    self.assertEqual(report.summary.dependencies_measured, measured)
                    self.assertTrue(all(item.dependency.version_source == "resolved_snapshot"
                                        for item in report.measurements))
            attempt.assert_not_called()

    def test_unreadable_or_non_utf8_baseline_preserves_existing_discovery_error(self):
        self.path.write_bytes(b"\xff\n")
        with patch("libyears.scan.fresh_resolution") as attempt:
            with self.assertRaises(UnicodeDecodeError):
                self.scan()
            with patch.object(Path, "read_bytes", side_effect=PermissionError):
                with self.assertRaises(PermissionError):
                    self.scan()
            attempt.assert_not_called()

    def test_rejected_source_is_never_sent_to_a_qualified_worker(self):
        with (patch("libyears.python_preview_supervisor.destination_boundary_available", return_value=True),
              patch("libyears.python_preview_supervisor.qualify_installation") as qualify):
            for extra in ("--extra-index-url https://invalid.example", "beta @ file:///local",
                          "alpha", "-r more.txt", "-e ./editable", "x[unsupported]"):
                with self.subTest(extra=extra):
                    self.path.write_text(f"alpha\n{extra}\n")
                    report = self.scan()
                    self.assertEqual(report.fresh_resolution_preview,
                                     PreviewEvidence("failed", "resolver_source_refused"))
                    self.assertEqual(len(report.unmeasurable), 2)
            qualify.assert_not_called()
            self.lookup.assert_not_called()

    def test_missing_nonblock_preserves_static_findings_without_launch(self):
        self.path.write_text("alpha>=1\n")
        # The real supervisor must refuse before attempting to launch a worker.
        with (patch("libyears.python_preview_protocol.os", wraps=os) as protocol_os,
              patch("libyears.python_preview_supervisor.subprocess.Popen") as launch,
              patch("libyears.scan._same_declarations") as recheck):
            del protocol_os.O_NONBLOCK
            report = self.scan()
        self.assertEqual(report.fresh_resolution_preview,
                         PreviewEvidence("unavailable", "resolver_boundary_unavailable"))
        self.assertEqual([(row.name, row.reason) for row in report.unmeasurable],
                         [("alpha", "non_exact_version")])
        self.assertEqual(report.by_ecosystem["pypi"].dependencies_discovered, 1)
        self.assertEqual(report.by_ecosystem["pypi"].dependencies_measured, 0)
        launch.assert_not_called()
        recheck.assert_not_called()
        self.lookup.assert_not_called()

    def test_partial_preview_reuses_direct_snapshot_path_and_keeps_row_failure(self):
        self.path.write_bytes(b"Alpha_Pkg>=1.0 # minimum\r\nbeta\r\n")
        rows = (success("alpha-pkg", "1.2"), RegistryFailure("beta", "2", "release_date_missing"))
        with (patch("libyears.scan.fresh_resolution", return_value=self.reply(*rows)) as attempt,
              patch("libyears.scan._same_declarations", return_value=True) as recheck):
            report = scan_mixed_repository(self.path, pypi_lookup=self.lookup, npm_lookup=success,
                                           rubygems_lookup=success, ca_bundle="selected trust")
        attempt.assert_called_once_with(self.path.read_bytes(), ca_bundle="selected trust")
        recheck.assert_called_once_with(self.path, self.path.read_bytes())
        self.lookup.assert_not_called()
        self.assertEqual(report.fresh_resolution_preview, PreviewEvidence("partial", runtime=RUNTIME))
        self.assertIsNone(report.source_results[0].evidence.snapshot_source)
        self.assertEqual(report.by_ecosystem["pypi"].dependencies_discovered, 2)
        measurement, = report.measurements
        self.assertEqual((measurement.dependency.name, measurement.dependency.used_version,
                          measurement.dependency.version_source, measurement.libyears),
                         ("Alpha_Pkg", "1.2", "fresh_resolution_preview", 0.0))
        gap, = report.unmeasurable
        self.assertEqual((gap.name, gap.reason), ("beta", "release_date_missing"))

    def test_terminal_failure_and_all_ages_absent_preserve_original_rows_and_sibling(self):
        self.path.write_text("alpha\nbeta\n")
        (self.root / "package.json").write_text('{"dependencies":{"npm-dep":"^1"}}')
        (self.root / "package-lock.json").write_text(
            '{"lockfileVersion":3,"packages":{"node_modules/npm-dep":{"version":"1.0.0"}}}')
        failures = iter(RegistryFailure(name, "2", "registry_error") for name in ("alpha", "beta"))
        for result, status, reason, runtime in (
            (self.reply(*failures), "failed", "resolver_comparison_unavailable", RUNTIME),
            (PreviewFailure("resolver_protocol_error", RUNTIME), "failed", "resolver_protocol_error", RUNTIME),
            (PreviewFailure("resolver_source_refused", RUNTIME), "failed", "resolver_source_refused", RUNTIME),
            (PreviewFailure("resolver_timeout", RUNTIME), "failed", "resolver_timeout", RUNTIME),
            (PreviewFailure("resolver_unavailable"), "unavailable", "resolver_unavailable", None),
            (PreviewFailure("resolver_boundary_unavailable"), "unavailable", "resolver_boundary_unavailable", None),
        ):
            with (self.subTest(reason=reason),
                  patch("libyears.scan.fresh_resolution", side_effect=[result]),
                  patch("libyears.scan._same_declarations", return_value=True)):
                report = self.scan()
                self.assertEqual(report.fresh_resolution_preview, PreviewEvidence(status, reason, runtime))
                self.assertEqual([(r.name, r.reason) for r in report.unmeasurable],
                                 [("alpha", "non_exact_version"), ("beta", "non_exact_version")])
                self.assertEqual(report.summary.dependencies_measured, 1)
                self.assertEqual(report.measurements[0].dependency.ecosystem, "npm")
                self.assertEqual(report.by_ecosystem["pypi"].dependencies_discovered, 2)
                self.assertEqual(report.by_ecosystem["npm"].dependencies_discovered, 1)
                self.lookup.assert_not_called()

    def test_preview_reports_only_the_category_of_explicit_trust(self):
        self.path.write_text("alpha\n")
        bundle = "private-test-bundle.pem"
        adapter = Mock(tls_trust=f"explicit CA bundle: {bundle}")
        for proposal in (self.reply(success("alpha", "1")), PreviewFailure("resolver_timeout", RUNTIME)):
            with (self.subTest(proposal=proposal),
                  patch("libyears.scan.fresh_resolution", side_effect=[proposal]),
                  patch("libyears.scan._same_declarations", return_value=True),
                  patch("libyears.scan.PyPIAdapter", return_value=adapter)):
                report = scan_mixed_repository(self.path, ca_bundle=bundle,
                                               npm_lookup=success, rubygems_lookup=success)
                verbose = format_human(report, ".", verbose=True)
                self.assertIn("TLS trust: explicit CA bundle", verbose)
                self.assertNotIn(bundle, verbose)
                self.assertNotIn(bundle, format_json(report, "."))

    @unittest.skipUnless(getattr(os, "O_NONBLOCK", 0), "real declaration recheck needs a nonblocking open")
    def test_recheck_accepts_original_bytes_and_discards_changed_or_missing_input(self):
        changes = ["unchanged", "same size", "line endings", "comment", "remove"]
        if hasattr(os, "mkfifo"):
            changes.append("fifo")
        for change in changes:
            with self.subTest(change=change):
                self.path.write_bytes(b"alpha\r\n")

                def resolving(body, **_):
                    reply = self.reply(success("alpha", "1"))
                    if change == "same size":
                        self.path.write_bytes(b"omega\r\n")
                    elif change == "line endings":
                        self.path.write_bytes(b"alpha\n")
                    elif change == "comment":
                        self.path.write_bytes(b"alpha # edit\r\n")
                    elif change in ("remove", "fifo"):
                        self.path.unlink()
                        if change == "fifo":
                            os.mkfifo(self.path)
                    return reply

                with patch("libyears.scan.fresh_resolution", side_effect=resolving):
                    report = self.scan()
                if change == "unchanged":
                    self.assertEqual(report.fresh_resolution_preview, PreviewEvidence("complete", runtime=RUNTIME))
                    self.assertEqual(report.summary.dependencies_measured, 1)
                    continue
                self.assertEqual(report.fresh_resolution_preview,
                                 PreviewEvidence("failed", "resolver_input_changed", RUNTIME))
                self.assertEqual(report.unmeasurable[0].reason, "non_exact_version")
                self.assertEqual(report.summary.dependencies_measured, 0)
                self.lookup.assert_not_called()
