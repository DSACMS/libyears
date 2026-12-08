# Feature 009 — Default Python fresh-resolution fallback

## Authority and status

The human selected this behavior on 2026-12-07: ordinary scans should attempt a
bounded wheel-only pip dry run for supported Python declarations missing exact
versions and label resulting ages **fresh resolution preview**. The subsequent
human decision requires **explicit project-scoped acceptance of disclosure of
direct and resolver-discovered transitive names to public PyPI**. Once accepted,
eligible scans attempt resolution automatically. Without acceptance they preserve
static results and explain how to enable it. A static-only override remains.

This is a prospective specification, not shipped behavior or execution authority.
Read its disposition in [reviews.md](reviews.md). This assignment covers scoped
discovery, specification, fresh non-author review and local documentation/commits.
No implementation, new live resolver run, installation or publication is authorized.
Technical planning requires a separate grant after this gate.

[Evidence](evidence.md) records the motivating demo and historical investigation.
This adds a capability; available history does not support calling it a regression
of automatic resolution. SPDX and further SBOM work remain outside this feature.

## S1 — Claim, population and precedence

The preview answers what pip proposes for a fresh environment **at this scan's
time**, using the selected constraints, running Libyears interpreter/platform and
public PyPI. It establishes no installed, deployed, previously used, locked or
historically reproducible environment. Wheel availability, dependency constraints,
Python compatibility and pip behavior can change selections. Registry comparators
retain the current PyPI latest-stable/date policy, independently of pip compatibility.

Existing discovery defines the direct population: root requirements.txt for a
directory, or the existing direct requirements-file interface. No pyproject,
recursive includes, constraints files, extra/group/marker interpretation or new
population discovery is added. Do not infer production scope: explicitly recorded
test/tool declarations still count. Preserve current duplicate/count behavior.
Resolver-discovered transitive selections participate in resolution but never
become measured direct rows or increase the denominator.

Apply these rules before starting any resolver process:

1. `--no-python-resolution` suppresses automatic resolution, including capability
   probes and resolver network access, regardless of saved acceptance.
2. Any explicit `--resolved FILE` suppresses automatic resolution for the **entire
   Python source**. Preserve today's exact snapshot parsing, normalized joins,
   rejection diagnostics and compatibility checks. A partial, empty, rejected-line,
   conflicting or incompatible snapshot is never silently completed or rescued.
   Accepted independent entries survive as today. An unreadable explicit snapshot
   remains a CLI filesystem error, not permission to fall back.
3. With no explicit snapshot, exact repository pins retain `requirements_exact`
   evidence. Do not resolve to replace them, resolve merely because their registry
   dates are unavailable, or replace conflicting declarations. If all relevant
   versions are already exact, no pip probe or run occurs.
4. Only remaining supported missing-version declarations can trigger S2–S5. Use
   all admitted direct declarations, including exact pins, in **one joint** fresh
   resolution. Do not resolve each missing name independently or drop obstructing
   declarations to improve yield. An automatically proposed version never replaces
   or demotes an exact pin; disagreement invalidates the entire preview proposal.

Mixed evidence is allowed: exact pins keep their existing attribution and only
eligible previously missing rows gain `fresh_resolution_preview`. An automatic
failure preserves static exact results and all existing unmeasurable declarations.
The preview is additional version evidence, never discovery authority.

## S2 — Explicit project-scoped disclosure acceptance

Prospective exact CLI options (no abbreviation):

| Option | Behavior |
| --- | --- |
| `--accept-python-resolution-public-pypi` | Persist acceptance for this selected Python project/source, then perform an ordinary scan; run the fallback only if otherwise eligible. |
| `--revoke-python-resolution-public-pypi` | Remove that scope's acceptance and scan statically for Python in this invocation. |
| `--no-python-resolution` | Ignore acceptance and suppress resolution for this invocation; do not revoke stored acceptance. Existing static evidence and normal registry lookups remain available. |

Accept and revoke together, repeated acceptance/revocation options, or either
action without an existing safely attributable Python declaration source are
sanitized usage errors, exit1 before mutation or scans. Acceptance with
`--no-python-resolution` records the explicitly requested choice but runs no
resolver; acceptance with `--resolved` records the choice but preserves explicit
snapshot precedence. Revocation is idempotent and takes precedence over saved
acceptance. No global acceptance flag, environment variable, repository-supplied
configuration or implicit acceptance from a successful public metadata lookup.

Scope acceptance to the exact canonical local project directory **and selected
declaration file within it**. A directory and direct-file scan of its same root
requirements.txt share acceptance; a different file, copied/moved checkout or
different worktree does not. Ordinary declaration edits within the accepted scope
retain acceptance and remain subject to S3. This is standing disclosure permission
for that project/source, not a signature of particular bytes or public provenance.
Explicit local reuse of the same directory/source retains the choice until revoked;
document revocation before repurposing a path. Never key acceptance only by package
names, repository remote, checkout content, basename or a flag inside the checkout.

Persist only a versioned local receipt for the active user's scope and the accepted
policy, outside the checkout, Git metadata and temporary storage. Receipt storage
is Libyears-owned user application state, not a database, general configuration
system or trust-bundle discovery route. Technical planning must fix supported OS
locations, safe path identity and atomic/private storage mechanisms. No scanning
home/config directories, credential access or importing target code to find state.
Unrecognized, malformed, unsafe or unreadable state never grants acceptance. An
explicit accept/revoke that cannot safely persist fails exit1 before resolution;
an ordinary scan continues statically with `acceptance_state_unavailable`.
Revocation must prevent future use of the removed receipt; concurrent updates may
not resurrect revoked state. A copied receipt cannot authorize another scope.

The accepted policy permits disclosure to public PyPI of normalized direct names,
their constraints and names/requests discovered while resolving transitive metadata,
plus normal interpreter/platform and network request information. Public wheel
retrieval is permitted within S4. A name can be private despite plain syntax; no
positive public-namespace proof is claimed and public namesake selection remains
possible for undisclosed private intent. Positive source directives or unsupported
input still refuse under S3. Acceptance authorizes neither private endpoints nor
credentials, extra indexes, arbitrary URLs or bypassing TLS verification.

Without acceptance, do not probe pip or transmit missing names for resolution.
Preserve existing static lookup behavior for exact evidence: this feature does
not repair Python's existing fixed-public-namespace limitation. Ordinary output
must say resolution was not attempted, explain the disclosure scope and show:

```text
python -m libyears PATH --accept-python-resolution-public-pypi
```

Here PATH is the user's selected project, not a retained private path. Do not prompt
interactively or block scripts waiting for consent. Once acceptance exists,
`python -m libyears PATH` automatically attempts the eligible fallback. Neither
acceptance nor its persistence is a request to force resolution on exact-only input.

`--no-python-resolution` alone is the supported static-only/read-only route: no
resolver process, report, temporary resolver workspace or acceptance-state write.
A separately requested explicit acceptance/revocation still performs its stated
local receipt mutation; combining these flags does not make that invocation
read-only. Resolution remains suppressed. The static-only override does
**not** promise a network-free scan: current registry adapters can still request
metadata for exact evidence and sibling ecosystems. Offline callers must also
deny network externally; lack of network degrades under existing registry rules.
No new global offline/cache mode is part of this feature.

## S3 — Closed input admission

Before probing pip or making resolver requests, read one stable, bounded, regular
declaration-file snapshot with safe no-link attribution. Apply existing discovery
to that same snapshot; do not pass the original file/path to pip. Decode UTF-8;
retain existing blank/whitespace-comment behavior. The automatic input subset is:

- bare safe normalized package names;
- `NAME>=N[.N...]` numeric-dotted minimums;
- `NAME==N[.N...]` literal numeric-dotted exact pins needed in the joint proposal.

Names follow current Python normalization and must be valid named pip requirements,
not options or paths. No wildcard, arbitrary equality, local/epoch/prerelease pin,
compound range, extras, marker, escape, continuation, variable expansion, hash option
or unsupported operator enters this first resolver subset. This narrower admission
does not retract today's static or explicit-snapshot capabilities.

Reject the **whole automatic attempt**, not a sanitized subset, if any noncomment
line cannot be admitted, duplicate normalized declarations occur (even agreeing
duplicates), or any existing conflict exists. Preserve the existing static result
and population; unsupported lines do not disappear. In particular, never follow
or hand pip `-r`, `-c`, index/extra-index/find-links/trusted-host/no-index directives,
editable/VCS/direct URLs, file paths, local projects, archives, configuration
settings or certificate options. No recursive files are opened. This refuses
explicit private/mixed-source inputs before names reach the resolver; it cannot
discover private intent absent such evidence, as disclosed in S2.

Generate only admitted named requirements in private scratch input. Do not supply
the project directory, pyproject/setup files, target interpreter, environment,
configuration, shell text or raw requirement-file options. The original source
must still match the captured bytes before accepting a proposal; a change discards
the proposal with `input_changed`, without starting a second attempt.

## S4 — Execution, network and resource boundary

Pip is an **optional installed external resolver**, not a Libyears runtime library
dependency. Libyears remains standard-library-only. Never install, upgrade,
bootstrap or import pip into the main process to make the fallback available.
Use only the trusted pip associated with the running Libyears interpreter,
launched outside the target in isolated Python mode through a trusted installed
launcher; no PATH executable selection, target `.venv`, target module imports,
site/project startup customization from the checkout or alternate interpreter
discovery. Installed interpreter/pip code is trusted tooling, not target code.

Resolve for that interpreter's Python version, implementation, ABI, OS and machine
platform. Ignore installed distributions when selecting dependencies; do not freeze,
inspect installed versions for evidence, construct a virtual environment or
override Python/platform to improve yield. Record this context, pip version and
UTC start/end in safe evidence. Capability probes must be local, noninteractive,
bounded and forbidden unless S1–S3 and acceptance already permit an attempt.

The operation must provide pip's documented dry-run, ignore-installed, wheel-only
for **all** dependencies, noninteractive, no-version-check, no-cache and JSON-report
semantics. Perform full dependency resolution; `--no-deps` is not a substitute.
Do not execute setup.py, build backends, wheel entry points or target/package code;
do not build sdists or install/uninstall any package, even a build dependency.
Temporary wheel/metadata downloads and wheel metadata inspection are permitted.
They do not establish artifact/content, deployment or reproducibility assurance.

Do not inherit pip configuration of any level, requirements/constraints settings,
Python import overrides, index/credential/keyring/netrc settings, caches, proxies,
client certificates or executable-search settings. No ambient pip setting can
disable dry-run, enable installation/building, add sources or write elsewhere.
Use a closed child environment and prevent config/credential reads rather than
inspect them. Working directory and all writable temporary locations are private
scratch; target and installed-environment bytes remain unchanged.

Only verified HTTPS to `pypi.org` port443 for public index/metadata and
`files.pythonhosted.org` port443 for PyPI-linked wheel/metadata artifacts is allowed.
No arbitrary port, URL credentials, local/private-network address, downgrade or
off-policy redirect. Validate every request/redirect and candidate source **before**
contact, including transitive direct references and metadata-derived links. Reject
VCS, local files/projects, sdists and unapproved origins before pip opens/fetches
them, even if they occur only transitively. Safe named transitive constraints may
be evaluated by pip; unsupported source semantics abort the attempt. Do not forward
raw target data beyond admitted requirements and the S2 disclosure policy.

`--dry-run`, `--only-binary`, `--isolated`, an explicit index URL or after-the-fact
report inspection alone do not enforce these requirements. Planning must demonstrate
preventive controls over pip's full input, configuration, filesystem and transport
behavior, including transitive URLs and redirects, without a new server/container
or third-party runtime framework. Resolver transport remains behind an explicit
adapter boundary. If installed pip or host primitives cannot enforce any required
boundary, decline with `resolver_boundary_unavailable`; never weaken the promise.

For the resolver use a validated explicit `--ca-bundle` when supplied; otherwise
use the existing shared verified trust selection without new trust enumeration or
credential discovery. Forward only the resulting approved trust to the controlled
transport. No inherited pip trust policy or trusted-host bypass. If equivalent
verified transport cannot be established, decline. Do not print/store bundle paths,
certificate identity/content, environment values, raw pip stderr or request URLs.
Sibling trust and registry adapter policies remain unchanged.

Fixed per-scan limits, with no automatic retries or ceiling expansion:

| Resource | Maximum |
| --- | --- |
| Declaration input | 1MiB; 100 admitted distinct direct names; 4KiB per line |
| Attempts | One joint proposal per Python source, one source per invocation |
| Elapsed lifecycle | 120 seconds total, including probes, resolution and validation; at most 5 additional seconds for forced termination/cleanup |
| Process resources | 60 CPU seconds and 1GiB memory across the resolver process tree; no package/tool grandchildren |
| Resolver HTTP | 256 requests including redirects; 15s per request; no retries; 256MiB total response bytes |
| Individual responses | 8MiB index/metadata; 128MiB wheel |
| Scratch space occupied | 512 MiB per scan at any instant, across all resolver scratch, including downloads, generated inputs, temporary files, the report and captured logs on disk |
| Report/entries | 8MiB JSON; 2,000 install entries; nesting depth32 |
| Diagnostic streams | 1MiB stdout and 1MiB stderr, captured privately, never streamed raw |

Place all on-disk scratch for the attempt, including supervisor output, in one
private allocation domain with a hard capacity. The enforcing mechanism must
refuse any allocation that would exceed the cap before the extra space is
consumed. The cap covers data and filesystem overhead attributable to the
domain, including space still held by open files after unlinking. Reuse is
permitted once space is released. Repeated writes within the cap can still
cause I/O contention. Refuse with `resolver_boundary_unavailable` before
resolution if the domain cannot enforce the cap or if any scratch writer can
allocate outside it. A capacity refusal during the attempt triggers the
limit-failure handling below.

Limits include transitive/backtracking work and must bound live consumption, not
only inspect it after completion. Existing registry-measurement budgets remain
separate and unchanged; they are not reset/replenished by this attempt. If hard
enforcement is unavailable, decline before resolution. Timeout/cancellation/limit
or child failure terminates and reaps the whole resolver tree and discards the
proposal, preserving ordinary scan facts. No partial JSON from an unsuccessful
child is version evidence. Interrupts retain normal interrupt semantics after
cleanup rather than reporting a successful completed scan.

Create private scratch only after admission, never in the target or an existing
pip cache. Delete reports, wheels, generated requirements and logs on every normal,
error and interrupt path. No automatic durable raw report/cache. If safe deletion
fails, do not follow escaping links or delete unrelated files: report a sanitized
`cleanup_failed` qualification, retain no preview evidence and return exit2 after
rendering available sibling/static results. Crash/power-loss cleanup is best effort,
not a guarantee; private leftovers are never reused as evidence. No broad startup
search or deletion of old directories is authorized.

## S5 — Report and selection acceptance

Accept only pip installation report **version string `"1"`**, the stable format
introduced in pip23.0. Version0 was experimental: the demo converter's acceptance
of0/1 is not the product contract. Unknown/number/null versions decline; do not
upgrade pip automatically. Planning must identify a bounded supported pip-version
range with control witnesses; report-version compatibility alone is insufficient.

Require a successful child, a complete bounded single UTF-8 JSON object, no duplicate
JSON keys/nonfinite numbers/trailing data/invalid Unicode, a nonempty pip-version
string agreeing with the trusted launch, and environment strings agreeing with the
captured interpreter/platform. Validate the whole install list and mandatory
report-v1 item types: metadata.name/version, is_direct, requested, is_yanked and
download_info. Unknown additive fields are uninterpreted, not new authority.
Require safe normalized names, exact nonempty versions in the supported existing
snapshot version-token syntax, no duplicate normalized identities (even agreeing),
no direct references, no directory/VCS evidence and wheel origin/identity consistent
with the preapproved transport records. `is_direct` describes URL origin, **not**
direct-dependency population. `requested` must agree with the named root set, but
neither flag can add rows. Do not infer public origin merely from `is_direct=false`.

Every admitted root must have exactly one compatible selection. Exact root pins
must match textually. For bare/minimum roots apply the current conservative
snapshot compatibility checks; do not introduce a new general version framework.
Report absence, malformed identity, duplicate/conflict or incompatible root
invalidates the **entire proposal**. This avoids presenting a partial successful
environment resolution. A validated proposal can nevertheless produce partial
**age** coverage: missing PyPI releases/dates or registry failures leave individual
direct rows unmeasurable, retaining safely established proposed versions and basis.
Unrelated malformed transitive report entries also reject the whole proposal.

No readback of a temporary generated freeze through `--resolved` may erase preview
provenance. Explicit snapshots remain their existing narrow `pip_freeze_exact`
contract and do not acquire an inferred fresh-resolution claim.

## S6 — Reporting and compatibility

Human output must show **Fresh resolution preview** in ordinary mode whenever
preview versions contribute, label each preview row's source `preview`, and qualify
Python **and any legacy repository aggregate containing preview rows**. For mixed
input, say how many direct rows use exact versus preview evidence; existing
exact rows are never labeled installed or preview. Show declared N, measured M/N,
remaining unmeasurable reasons and the interpreter/platform/index policy. Explain
that this is a proposed fresh environment, not installed or deployed versions.
Do not hide this basis behind verbose mode or let a low total imply full coverage.

For eligible missing inputs, ordinary output also explains any not-attempted,
declined or failed resolution and the applicable enable/static-only instruction.
Verbose adds sanitized budgets/context/limitations, never raw pip output. JSON
contains the same facts and no human prose interspersed on stdout. No changes to
the independent Maven/SBOM view populations or their arithmetic.

The new release uses **JSON schema4** for all reports: existing schema3 scalar
summaries can now include freshly proposed Python versions, so silent schema3
reuse would change their evidential meaning. Other ecosystem structures and
calculations retain their prior meanings. Do not add parallel duplicate Python
totals or count one declaration twice. No schema3 compatibility-output switch.
Documentation/release notes must call out this public-contract migration.

Preserve existing row fields, count/null/coverage arithmetic and date policy.
`used_version` on a preview row is the proposed version, explicitly distinguished
by `version_source: "fresh_resolution_preview"` and
`python_evidence: {"basis": "fresh_resolution_preview"}`. Exact/snapshot source
values remain `requirements_exact`/`resolved_snapshot`. The same evidence and
`proposed_version` survive on an unmeasurable preview row after date lookup fails;
do not invent used release timestamps. Non-preview rows keep their old shapes.

For a present Python source, `version_evidence.pypi` retains declaration_source and
snapshot_source (automatic resolution never sets snapshot_source), and adds
`fresh_resolution` with these required fields:

| Field | Values/shape |
| --- | --- |
| `status` | `not_needed`, `disabled`, `explicit_snapshot`, `acceptance_required`, `declined`, `failed`, `accepted` |
| `reason` | null for accepted/not_needed/disabled/explicit_snapshot/acceptance_required; otherwise one stable reason below |
| `acceptance` | `accepted`, `required`, `unavailable`, `not_consulted`; no receipt path or project identity |
| `context` | null unless safely established; otherwise object with `python_version`, `implementation`, `sys_platform`, `platform_machine`, `pip_version` strings, `index_policy: "public_pypi"`, and `started_at`/`ended_at` UTC timestamps |
| `proposed_direct` | array of `{name, version}` for accepted root selections only; [] for any discarded/unattempted proposal |
| `limitations` | fixed identifiers: `fresh_not_installed`, `host_context_only`, `public_namespace_assumed`, `time_dependent_selection`, `wheel_only` |

Actual status ordering follows S1, then acceptance, S3 admission, capability,
execution and S5 validation. If acceptance is needed on otherwise exact-only input,
status remains not_needed; do not solicit unused permission. Disabled/explicit
snapshot/exact-only paths use not_consulted; a successful explicit accept is
acknowledged separately in ordinary diagnostics even if precedence suppresses pip.
Rejected receipt state with eligible missing versions is declined/unavailable.

Stable declined/failed reasons: `acceptance_state_unavailable`,
`unsupported_resolution_input`, `resolution_input_limit`, `input_changed`,
`pip_unavailable`, `unsupported_pip`, `resolver_boundary_unavailable`,
`resolver_trust_unavailable`, `resolution_failed`, `resolution_timeout`,
`resolution_limit`, `resolution_source_refused`, `invalid_resolution_report`,
`unsupported_report_format`, `resolution_selection_conflict`, `cleanup_failed`.
Declined means no resolution started; failed means a started attempt yielded no
admissible proposal. Context may record completed capability facts on decline;
never fabricate unknown context values. If partial context is unavailable, context
is null. Trust failure is declined when known before start, failed otherwise.

Known discovery N remains unchanged when resolution declines/fails: existing exact
M may survive and coverage is M/N, including0/N. Do not turn resolver failure into
unknown population, a fabricated source error or null coverage when discovery
succeeded. Keep existing row failure reasons; the resolution object supplies the
additional attempt reason. Existing discovery failures remain source_errors and
never trigger resolution. Registry/date failures after proposal acceptance retain
existing row reasons. A normal partial/failed preview scan exits0; usage/state-write
errors exit1; cleanup/systemic containment failures exit2 with safe surviving output.

## S7 — Required deterministic acceptance evidence

These are future witnesses, not tests claimed to have run. Use offline fixtures,
injected transport/process/state seams and unittest; no live resolver in the suite.
Assertions must check no forbidden action before/after a refusal, not only status.

| AC | Required behavior/witness |
| --- | --- |
| 01 | Seven bare/minimum declarations shaped like the demo, accepted scope and conforming resolver: ordinary invocation automatically attempts one joint proposal, measures admitted direct selections only, labels preview/coverage/limits; arbitrary fixture versions/dates, not historical acceptance constants. |
| 02 | No acceptance: 0 resolver probes/requests, static results preserved, public disclosure explanation and exact enable instruction; accepted subsequent ordinary scan attempts automatically. |
| 03 | Durable acceptance scoped to directory/file; another file/checkout/worktree/copy cannot inherit; edits retain permission; explicit revocation and concurrency cannot resurrect it; unsafe/malformed state fails closed; no repository-forged receipt. |
| 04 | Static-only alone suppresses probes, workspace/state writes and resolver requests even after acceptance; does not claim registry-wide offline behavior. Combined explicit acceptance/revocation performs only its requested receipt mutation while resolution stays suppressed. Verify both combined cases and persistence/revocation on the next ordinary invocation. Disabled plus explicit snapshot preserves snapshot measurement. |
| 05 | Exact-only, no Python source, empty declarations, declaration discovery failure, and exact versions with unavailable dates: no pip. Mixed pins/nonexact resolve together; pins preserve evidence and count once. |
| 06 | Matching, missing, partial, empty, rejected-line, conflicting/incompatible explicit snapshots and unreadable snapshot preserve current outcomes and make 0 resolver calls; no silent repair. |
| 07 | Every disallowed line/directive/duplicate/conflict/oversized or changing/unsafe source blocks the whole automatic proposal before prohibited input disclosure; ordinary unmeasurable population and exact siblings survive. |
| 08 | Adversarial ambient pip/global/site/user/env/proxy/credential/cache/import settings cannot alter execution or be inspected for authority; target modules and .venv are never loaded; installed packages do not affect proposal. |
| 09 | Direct and transitive VCS/path/sdist/foreign URLs, private addresses, redirect escapes and source-build attempts are blocked **before contact/open/execution**; approved wheel metadata/download access is bounded; no install/build/process escape. |
| 10 | Missing/unsupported pip, unavailable platform controls/trust, nonzero child, no compatible wheel, resolution conflict and transport failure preserve static/sibling results and report sanitized reason; no retry or source downgrade. |
| 11 | Exercise every fixed budget at its limit and overflow, including streaming bytes/scratch occupancy/CPU/memory/tree lifetime/logs and redirects/backtracking; termination/reaping, cancellation and cleanup paths; no partial evidence or cache reuse. Verify the scratch-specific witness below. |
| 12 | Report1 acceptance, report0/unknown refusal, missing/wrong fields/types, duplicate JSON/identity keys, malformed/oversized/truncated reports, inconsistent context/origin/root sets, flag semantics and incompatible selections; zero proposal leakage from any whole rejection. |
| 13 | Transitives ignored for N/ages; same-name normalization; proposed versions retained with basis when a direct date/registry lookup fails; preserved PyPI date policy, exact zero and365.25-day arithmetic. |
| 14 | Ordinary/verbose/JSON agree on evidence, status, M/N and mixed aggregates; schema4/basis explicit; exact and explicit-snapshot rows retain semantics; unknown/unavailable/empty coverage and independent sibling views unchanged. |
| 15 | Source/installed environment unchanged; no target scratch, raw report/log/credential/trust-path disclosure; all cleanup outcomes observable; unsafe state mutation exit1 and cleanup failure exit2 preserve stated output. |

For AC11, exercise the proposed enforcement mechanism offline with a small cap
and synthetic files. Account for allocation units and filesystem overhead. In
one trial, occupy the domain with multiple files, each below the cap. Unlink
one while keeping it open. With its space still charged, require the mechanism
to refuse an allocation that would exceed the cap before the excess is
consumed. Verify termination, reaping, proposal discard and scratch cleanup.
In a separate trial, unlink an open file, close it to release the space, and
verify that subsequent writes succeed with cumulative writes above the cap and
occupancy within it. Use the enforcing allocator's refusal and accounting as
evidence. Polling directory size after writes does not satisfy this witness.
Before claiming platform support, demonstrate enforcement at 512 MiB and verify
that every scratch writer shares the same allocation domain.

Future platform verification must demonstrate native controls on supported Linux,
macOS and Windows, including deterministic capability-refusal witnesses. Platforms
may decline resolution while retaining the existing static CLI; no false support
claim based on mocks. At the later authorized validation stage, run an accepted
ordinary invocation on the motivating real checkout and inspect population, basis,
coverage and gaps. Useful yield is required evidence, not guaranteed7/7 or1.17.
Do not execute that validation during specification. If no practical supported
configuration can safely provide useful preview yield, return to human product
review rather than ship an always-declining feature as completed.

## S8 — Contract migration and next gate

On implementation approval this bounded exception supersedes the Python-only
no-resolution/static-only promises in SPEC sections1–4,19,22–23 and AGENTS Runtime
only to the extent defined here. No sibling tooling execution is authorized. All
other ecosystems, source authority, metric arithmetic, no installation/project
execution, standard-library runtime, no server/database/container and publication
boundaries remain. Unaccepted/disabled/rejected inputs keep the static path.

The implementation documentation checkpoint must reconcile SPEC, AGENTS, README,
ECOSYSTEMS, CLI help and CHANGELOG: default eligibility after explicit project
acceptance; pip as optional trusted tooling; disclosure/withdrawal/storage scope;
download/temp-write/process boundary and budgets; exact/snapshot precedence;
report1 support; safe refusals and platform limits; schema4 preview aggregation;
static-only versus offline distinction; no historical/installed guarantee. Do not
change current usage examples to advertise unimplemented options in this stage.

Next gate: separately authorized technical planning and fresh architecture review,
specifically proving preventive pip controls, practical supported pip/OS scope,
safe durable acceptance and budgets within the standard-library/no-server boundary.
An architecture capability gap is not permission to relax this specification.
