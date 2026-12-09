# Feature 009 — Explicit Python fresh-resolution preview

## Decision and scope

The human selected the explicit maintainer workflow in run 009-0010. An
ordinary Libyears scan continues to read source declarations and use its
existing version evidence. A maintainer can choose to run pip externally for
a trusted project, convert the dry-run report to exact pins, and supply those
pins through `--resolved`. Libyears does not start pip, provision Python
environments, persist resolver consent or change its registry disclosure.
Automatic resolution is deferred. [Planning disposition](plan.md)

The prior automatic-resolution specification at this same path
is recoverable at Git commit `c9dc5d2b3e1164c95b4c5f01beec07d1b5b3bf47`.
The [evidence](evidence.md) retains the metrics observation and the earlier
containment work. The ordinary scan measured 0 of 7 direct Python dependencies.
With the supplied preview pins, the earlier scan measured 7 of 7 and displayed
1.17 libyears. These historical numbers motivate the workflow.

## Snapshot evidence

The repository's Python declarations define direct scope. Transitives can
influence pip selection and appear in the supplied pins. Entries for names
outside the declaration set never add rows, change the denominator or trigger
PyPI lookup. Exact declarations keep their versions and attribution with
matching or absent snapshot entries. A conflicting snapshot leaves that direct
dependency unmeasurable under the existing conflict rule. Only supported
nonexact declarations can use compatible supplied versions. Other ecosystem
measurements, date lookup, coverage, arithmetic and JSON schema 3 follow the
existing contract. [Resolved snapshot workflow](../../ECOSYSTEMS.md#resolved-snapshot-workflow)

The example prints **Fresh resolution preview** and names the resolver context.
It describes what pip would select at the time of the run, using the stated
Python, platform and source settings. It supplies no evidence of what is
installed, deployed or locked. The ordinary Python-only CLI output omits
snapshot labels. Tables that show a source column use `snapshot` for these
rows. Schema 3 JSON distinguishes `requirements_exact` from `resolved_snapshot`
in `version_source`. The workflow supplies the preview label because identical
pins can come from other sources.

## Offline converter

The next shipping slice is user documentation and a small standalone
standard-library converter based on the retained demo's report-to-pins step.
The demo is historical and local. Ship a reproducible conversion without
making maintainers copy or maintain that demo. The converter accepts one local
UTF-8 pip installation report (format `"1"`) and emits only newline-terminated
`NAME==VERSION` entries on stdout. It runs without pip, subprocesses or network
access. It neither reads declarations nor decides which names count.

Validate the entire input before emitting pins. Refuse unreadable or malformed
JSON, duplicate JSON keys, unsupported format and a missing or empty `install`
list. Each entry needs string `metadata.name` and `metadata.version`.
Names must match `[A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?` in full.
Versions must match `[0-9][A-Za-z0-9.!+_-]*` in full, the demo's literal
token subset. Reject repeated names after the existing Python normalization.
Each entry must have boolean `is_direct` set to false and a
`download_info.archive_info` object, with no `dir_info` or `vcs_info`.
Its `download_info.url` must be HTTPS to `files.pythonhosted.org` on the
default HTTPS port without user info and with a path ending in `.whl`.
Refuse the whole conversion on any unsupported entry. This is a conservative
check of recorded artifact URLs.
It gives no assurance about the report's producer, index policy, redirects or
earlier network requests. Failure exits nonzero, emits a short diagnostic on
stderr without copying report contents, and emits no pins on stdout.
[pip report format](https://pip.pypa.io/en/stable/reference/installation-report/)

## Maintainer workflow draft

Use a trusted project, Python/pip installation and package sources, with
requirements intended for public PyPI. Check the resolver configuration,
including extra indexes, proxies and requirement source settings. Avoid
private or mixed sources and requirements with direct references. Pip's
wheel-only dry run can contact indexes and download artifacts. External pip
can follow transitive URLs, redirects and local sources and reach metadata or
build hooks with the caller's permissions. Report checks happen after these
effects. The maintainer chooses and authorizes the external run and its access.
Libyears supplies no PyPI-only network boundary for that subprocess. Static
version discovery still permits Libyears' existing release-date requests
for eligible direct names to public PyPI and existing sibling registry requests.
[pip install](https://github.com/pypa/pip/blob/25.3/docs/html/cli/pip_install.rst)

From the Libyears checkout, set `project` to an absolute project directory and
`resolver_python` to the absolute path of the trusted Python executable with
report-format-1 pip. Keep the requirements unchanged from the pip run through the scan.
The planned converter path below is part of the shipping slice.

```sh
(
  set -e
  scratch=$(mktemp -d)
  trap 'rm -f -- "$scratch/report.json" "$scratch/resolved.txt"; rmdir -- "$scratch"' EXIT
  "$resolver_python" -m pip --disable-pip-version-check install \
    --dry-run --ignore-installed --only-binary=:all: --no-input --no-cache-dir \
    --index-url https://pypi.org/simple --report "$scratch/report.json" \
    -r "$project/requirements.txt"
  python3 tools/pip_report_to_pins.py "$scratch/report.json" > "$scratch/resolved.txt"
  printf '\nFresh resolution preview (public PyPI requested)\n'
  "$resolver_python" -c 'import platform; print(platform.python_version(), platform.system(), platform.machine())'
  "$resolver_python" -m pip --version
  python3 -m libyears "$project" --resolved "$scratch/resolved.txt"
)
```

If pip or conversion fails, use the ordinary static invocation. The report can
contain source details. Keep it private and delete it when finished.

## Small offline shipping check

Use a synthetic format-1 report with a matching exact pin, one compatible
selection for a nonexact direct declaration, and a report-only transitive.
Convert it and run the existing `--resolved` CLI path with mocked PyPI dates.
Check that the direct denominator stays at two, both direct rows can be
measured, and the example prints its preview heading. Check schema 3 JSON
for the exact row's `requirements_exact` and the preview row's
`resolved_snapshot` attribution. Assert the transitive triggers no lookup.
Change the reported exact version and check the existing conflict without
losing the independent row. Exercise an unsupported report, a duplicate
normalized identity and an off-policy or malformed entry after a valid
entry. Each must exit nonzero with no pins and stop the example before
the scan. The check requires no pip resolution or registry traffic.
Delivery of the converter and published user documentation
requires a separate shipping assignment.
