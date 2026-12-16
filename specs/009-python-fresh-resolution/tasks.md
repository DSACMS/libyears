# Feature 009 — Installed fresh-resolution preview task graph

## Readiness and scope

The [specification](spec.md) and [plan](plan.md#run-009-0028--installed-resolver-slice)
govern this first slice. The [review record](reviews.md) carries approval
status. T001 is **COMPLETE** in
[run 009-0029](reviews.md#run-009-0029--t001-packaging-verification).
T002 is **COMPLETE** in
[run 009-0030](reviews.md#run-009-0030--t002-pypi-boundary-verification).
T003 and installed checkpoint C1 are **COMPLETE** in
[run 009-0031](reviews.md#run-009-0031--t003-installed-worker-and-c1).
T004 and offline installed checkpoint C2 are **COMPLETE** in
[run 009-0032](reviews.md#run-009-0032--t004-ordinary-cli-and-installed-c2).
The [cold installed live check](evidence.md#run-009-0033--cold-installed-live-acceptance)
passed in run 009-0033. In run 009-0034 the maintainer **approved Feature 009
for release**. Publication requires separate authority.
[Release decision and candidate](release-validation.md)
Use the [repository workflow](../../SDD_WORKFLOW.md) for focused tests,
independent checkpoints, corrections and authorized local task commits.

| Task | Depends on | Result |
| --- | --- | --- |
| T001 | Implementation grant | One normal local installation with both pinned libraries; checkout static path intact |
| T002 | T001 | Owned metadata-only public PyPI transport and preventive admission |
| T003 | T002 | Qualified installed worker returns a complete typed direct proposal and comparison evidence |
| T004 | T003 and C1 | Ordinary CLI fallback, schema 4 and retained offline metrics witness, followed by C2 |

C1 independently checks the installed worker's preventive effects and
refusal paths before the ordinary CLI activates the feature. C2 is
independent read-only convergence of the shipped slice, including the
actual installation artifact, the replay and setup documentation.
Resolve material findings under the standing focused correction and
fresh-verification procedure before crossing either checkpoint.

### T001 — Minimal installable Libyears package

Add the root `pyproject.toml` defined in the normal-installation plan.
Use the existing module entry point and exact runtime pins. Retain the
applicable repository and Maven-derived license files. Keep the
distribution limited to Libyears and required license material.
Record the narrow Feature 009 exception to the current no-runtime-
dependencies rule when the package is introduced. Update the current
installation and dependency statements in AGENTS.md, SPEC.md, README.md
and CONTRIBUTING.md to describe the installed package and dependency-free
static checkout path. Keep unrelated ecosystem rules unchanged.

**Verify.** From staged trusted source, perform one non-editable
`python -m pip install --no-index --find-links WHEELHOUSE SOURCE`
in a fresh qualified Python environment that starts without either
resolver library. Allow dependency processing and build isolation.
Stage a clean source copy outside the repository. The local wheelhouse
holds one approved, exact setuptools wheel and the two runtime wheels,
each with recorded source and verified SHA-256. Record exact backend
and interpreter versions. If the build wheel is unavailable, obtain
bounded authorization for its approved source before the offline check.
Confirm the built wheel owns the installed module and worker files, declares both normal dependencies, preserves
LICENSE/NOTICE material, and excludes tests, personal files and replay
captures. From outside the source checkout, run the installed module's
ordinary entry point. In a separate clean interpreter without the
libraries, run `python -m libyears PATH` directly from the checkout and
confirm static behavior. No new release version or externally hosted
distribution is needed to verify the slice.

### T002 — Owned public PyPI admission and transport

Implement role-specific URLs for public Simple, advertised wheel Core
Metadata sidecars, and exact direct-name age requests. Validate URL
and candidate authorization before DNS or any candidate file access.
Bind a public numeric peer, verify hostname TLS, enforce bounded reads
and deadlines, check sidecar SHA-256 before parsing and keep a bounded
attempt-local cache. Keep policy refusals terminal and distinct from
per-row comparison errors. Reuse the established release-date parser.

**Verify.** At the real transport boundary with offline effect
instrumentation, witness a checked DNS answer, exact numeric dial and
verified TLS before HTTP. Independently exercise wrong-role URLs,
redirects, off-policy public and private destinations, private DNS
answers, TLS failure, size and timeout refusal and rate-limit stop.
Observe no prohibited DNS, socket, file or retry effect. Use no archive,
credentials, proxy or alternate index route.

### T003 — Installed worker and strict resolution

Qualify installed provenance, supported tooling and both preventive
controls before worker launch or preview lookup. Run the fixed isolated
worker with a bounded protocol, parent-selected verified trust and
bounded lifetime. Feed only stable admitted declarations and the
selected environment to the worker. Use the reviewed packaging and
resolvelib interfaces; admit compatible stable non-yanked wheel
metadata, apply the bounded dependency and diagnostics policy and
require a complete graph. Route ages only for accepted direct
selections and return the reviewed typed direct reply.

**Verify for C1.** Rebuild and install the T003 candidate using the
T001 verified wheelhouse. Confirm the artifact includes the new worker.
Witness the installed worker's isolated startup, trusted import roots,
explicit/default/pip-bundled trust and termination/reaping. Independently
make source and destination controls unavailable and observe no launch.
Exercise missing/incompatible tooling, checkout shadowing of another
installation, mismatched distribution and import roots, unsupported
layouts, local/direct URL dependency refusal before effects,
malformed or incomplete graph/reply, wrong digest/name/version and
invalid dependency metadata. Test legacy `License-File` diagnostics,
optional `Requires-Python`, malformed index Python constraints and
wheel-tag refusal. Distinguish terminal policy refusal during age
lookup from an ordinary age failure affecting one direct row.
Use synthetic/injected inputs and dates only.

### T004 — Ordinary fallback and installed offline acceptance

After C1, connect the ordinary scanner's Python results to the
preview trigger. Recheck declaration bytes and exact reply bindings,
reuse in-memory snapshot measurement, and render the reviewed schema 4
and labeled ordinary output. Preserve the static baseline, exact
pins, `--resolved`, `--no-python-resolution`, direct population, and
sibling behavior. Document the single install, qualified runtime,
direct-checkout route, disclosure and fallback behavior. Update existing
schema 3 references in the normative SPEC.md, README.md, ECOSYSTEMS.md,
AGENTS.md and offline tests. Add the new Python version source and
preview evidence to the current contract in SPEC.md. Preserve historical
schema 3 text and the exact NuGet v3 fixture bytes. Adapt the current
NuGet comparison only for the authorized schema marker change and
verify equality of the remaining fields. Update the existing exact-pin
smoke job's version assertion to schema 4 without changing its fixture
or adding a new live job. Keep the base offline source suite free of
resolver library dependencies.

**Verify for C2.** Repeat the T001 clean installation for the exact
candidate, outside the source tree. Use the normal installed module
entry point and ordinary path-only arguments under an out-of-distribution
harness. Use a test-only worker launcher as needed to inject low-level
transport effects in the worker. Require zero network effects and
verify that the wheel and production invocation expose no replay
fixtures or switch through arguments, environment, configuration or
protocol. Replay the admitted 009-0026 metrics
declarations, listings, sidecars and age responses with verified
hashes and zero external effects. Exercise the actual CLI, provider,
measurement and output; do not inject a completed resolver report.
Use a private reproduction manifest or authorized sanitized fixture.
The captured graph has 28 selections, seven direct pins, seven age
lookups and 7/7 measured versus 0/7 static. Check the exact retained
total via pandas, real zero comparisons for the six other rows, source
attribution, the preview label, affected totals and npm isolation.
Repeat the normal checkout command with neither library. Verify that
the normal installed CLI carries explicit, default and pip-bundled
trust into the qualified worker. Test static precedence, migration
to schema 4, availability and failure reasons,
stable input binding, partial ages and all-ages-unavailable behavior.
Run the deterministic regression suite and document the installed
and source results separately. The production launch/effect proof
from T003 and the installed acceptance both remain required. Cold live
validation and any publication are separate later grants.
