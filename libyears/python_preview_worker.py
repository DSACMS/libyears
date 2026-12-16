"""Fixed file entry point for the isolated Python preview worker."""

from pathlib import Path
import sys


def main():
    from importlib import metadata

    from libyears.pypi_preview import PublicPyPIPreview
    from libyears.pypi_preview_http import PreviewStopped, ResponseError
    from libyears.python_preview_protocol import (
        PreviewFailure, TOOL_VERSIONS, current_runtime, failure_message, read_message,
        read_request, reply_message, write_message,
    )
    from libyears.python_preview_trust import verified_context

    try:
        request = read_message(Path("request.json"))
        direct = read_request(request, current_runtime())
        if any(metadata.version(name) != version for name, version in TOOL_VERSIONS.items()):
            raise PreviewFailure("resolver_unavailable")
        context = verified_context(request["trust"])

        from resolvelib import ResolutionImpossible, ResolutionTooDeep
        from libyears.python_preview_resolver import resolve_direct
    except PreviewFailure as error:
        result = failure_message(error.reason)
    except (OSError, ValueError, TypeError, RecursionError, ImportError, metadata.PackageNotFoundError):
        result = failure_message("resolver_protocol_error")
    else:
        try:
            reader = PublicPyPIPreview((item.name for item in direct), context=context)
            rows, diagnostics = resolve_direct(reader, direct)
            result = reply_message(request, rows, reader.request_counts, diagnostics)
        except PreviewStopped:
            result = failure_message("resolver_source_refused")
        except (ResolutionImpossible, ResolutionTooDeep, ResponseError, ValueError, KeyError,
                RecursionError, ArithmeticError):
            result = failure_message("resolver_failed")
    write_message(Path("reply.json"), result)


if __name__ == "__main__":
    if len(sys.argv) != 1 or not (sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode):
        raise SystemExit(1)
    entry = Path(__file__).resolve()
    prefix = Path(sys.executable).absolute().parent.resolve().parent
    site = prefix / "lib" / "python3.11" / "site-packages"
    if (entry.parent.name != "libyears" or entry.name != "python_preview_worker.py"
            or not (prefix / "pyvenv.cfg").is_file() or not site.is_dir()):
        raise SystemExit(1)
    sys.path.append(str(site))
    if entry.parent.parent != site:
        # The parent qualified this fixed checkout entry. Bind only its package;
        # adding the checkout to sys.path would also expose unrelated modules.
        from importlib import util

        initializer = entry.parent / "__init__.py"
        spec = util.spec_from_file_location("libyears", initializer)
        package = util.module_from_spec(spec)
        sys.modules["libyears"] = package
        spec.loader.exec_module(package)
    main()
