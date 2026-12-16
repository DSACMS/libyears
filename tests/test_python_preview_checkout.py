"""Qualification of checkout code and virtualenv-only preview tooling."""

from contextlib import chdir
from importlib import util
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from libyears import python_preview_supervisor as supervisor
from libyears.python_preview_protocol import PreviewFailure, Runtime, TOOL_VERSIONS


CHECKOUT = Path(__file__).resolve().parents[1]
RUNTIME = Runtime("3.11.0", "darwin", "arm64", "26.7.3")


def write_distribution(site, package, version):
    """Make a minimal regular distribution with real discoverable ownership records."""
    code = site / package
    code.mkdir()
    (code / "__init__.py").write_text("")
    info = site / f"{package}-{version}.dist-info"
    info.mkdir()
    (info / "METADATA").write_text(f"Metadata-Version: 2.1\nName: {package}\nVersion: {version}\n")
    (info / "RECORD").write_text(f"{package}/__init__.py,,\n{info.name}/METADATA,,\n")
    return info


class CheckoutQualificationTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory())).resolve()
        self.enterContext(chdir(CHECKOUT))
        prefix = self.root / "venv"
        self.site = prefix / "lib" / "python3.11" / "site-packages"
        self.site.mkdir(parents=True)
        self.executable = prefix / "bin" / "python"
        self.executable.parent.mkdir()
        self.executable.touch()
        (prefix / "pyvenv.cfg").touch()

        # Exercise the qualified layout on every host without installing tooling.
        self.enterContext(patch.dict(sys.modules))
        for name in tuple(sys.modules):
            if name.split(".")[0] in TOOL_VERSIONS:
                del sys.modules[name]
        runtime_sys = SimpleNamespace(
            implementation=SimpleNamespace(name="cpython"), version_info=(3, 11),
            prefix=str(prefix), base_prefix=str(self.root / "base"),
            executable=str(self.executable), modules=sys.modules,
        )
        self.enterContext(patch.object(supervisor, "sys", runtime_sys))
        self.enterContext(patch.object(supervisor.sysconfig, "get_path", return_value=str(self.site)))

    def test_source_entry_and_pinned_venv_tools_have_separate_origins(self):
        for name, version in TOOL_VERSIONS.items():
            write_distribution(self.site, name, version)
        shadow = self.root / "shadow"
        shadow.mkdir()
        (shadow / "packaging.py").write_text("raise AssertionError('ambient packaging imported')\n")
        with patch.object(sys, "path", [str(shadow), *sys.path]):
            installation = supervisor.qualify_installation(RUNTIME)
            supervisor._bind_packaging(installation)
        self.assertEqual(installation.entry, CHECKOUT / "libyears" / "python_preview_worker.py")
        self.assertEqual(installation.executable, self.executable)
        self.assertEqual(Path(sys.modules["packaging"].__file__), self.site / "packaging" / "__init__.py")

    def test_missing_or_wrong_venv_pin_refuses_checkout(self):
        write_distribution(self.site, "packaging", TOOL_VERSIONS["packaging"])
        with self.assertRaisesRegex(PreviewFailure, "resolver_unavailable"):
            supervisor.qualify_installation(RUNTIME)
        write_distribution(self.site, "resolvelib", "0.0")
        with self.assertRaisesRegex(PreviewFailure, "resolver_unavailable"):
            supervisor.qualify_installation(RUNTIME)

    def test_preloaded_submodules_must_belong_to_the_selected_packages(self):
        for name, version in TOOL_VERSIONS.items():
            write_distribution(self.site, name, version)
        for name in ("libyears.foreign", "packaging.version", "resolvelib.resolvers"):
            with self.subTest(name=name), patch.dict(sys.modules):
                spec = util.spec_from_file_location(name, self.root / "outside.py")
                sys.modules[name] = util.module_from_spec(spec)
                with self.assertRaisesRegex(PreviewFailure, "resolver_unavailable"):
                    supervisor.qualify_installation(RUNTIME)

    def test_checkout_refuses_a_worker_linked_outside_the_package(self):
        package = self.root / "libyears"
        package.mkdir()
        (package / "__init__.py").touch()
        worker = package / "python_preview_worker.py"
        worker.touch()
        (self.root / "pyproject.toml").write_text('[project]\nname = "dsacms-libyears"\n')
        with chdir(self.root), patch.object(supervisor.sys, "modules", {}):
            self.assertTrue(supervisor._checkout_package(package))
            outside = worker.rename(self.root / worker.name)
            try:
                worker.symlink_to(outside)
            except OSError as error:
                self.skipTest(f"cannot create a file symlink: {error}")
            self.assertFalse(supervisor._checkout_package(package))

    @unittest.skipUnless(os.name == "posix", "requires a POSIX virtualenv interpreter launcher")
    def test_isolated_bootstrap_exposes_only_the_selected_checkout_package(self):
        # Use the production worker entry with a tiny probe as its package initializer.
        # The probe observes the child's import choices before any resolution.
        checkout = self.root / "checkout"
        package = checkout / "libyears"
        package.mkdir(parents=True)
        entry = package / "python_preview_worker.py"
        shutil.copyfile(CHECKOUT / "libyears" / entry.name, entry)
        initializer = package / "__init__.py"
        initializer.write_text(
            "from pathlib import Path\n"
            "import packaging\n"
            "Path('origins').write_text(__file__ + '\\n' + packaging.__file__)\n"
            "raise SystemExit(0)\n"
        )
        write_distribution(self.site, "packaging", TOOL_VERSIONS["packaging"])
        (self.site / "libyears.py").write_text("raise AssertionError('installed namesake imported')")
        workdir = self.root / "workdir"
        workdir.mkdir()
        for path in (checkout, workdir):
            (path / "packaging.py").write_text("raise AssertionError('ambient tooling imported')")

        self.executable.unlink()
        try:
            self.executable.symlink_to(sys.executable)
        except OSError as error:
            self.skipTest(f"cannot create a virtualenv interpreter symlink: {error}")
        subprocess.run([self.executable, "-I", "-S", "-B", entry],
                       cwd=workdir, env={}, capture_output=True, check=True, timeout=10)
        self.assertEqual((workdir / "origins").read_text().splitlines(),
                         [str(initializer), str(self.site / "packaging" / "__init__.py")])
