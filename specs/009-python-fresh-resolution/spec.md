# Feature 009 — Automatic static-first Python fresh-resolution preview

## Decision and scope

Run 009-0011 selects one ordinary Libyears invocation. Discover and measure
statically first. When a supported Python source yields zero measurements
because its declarations lack exact versions, try one wheel-only dry run and
feed validated pins internally to the existing Python snapshot measurement
path. No user-managed conversion, pin file, consent receipt or per-run
approval is required. The existing explicit `--resolved FILE` interface
remains available. This is a specification for later implementation.

The [metrics demo](evidence.md#what-the-evidence-establishes) measured 0 of 7
direct Python dependencies statically and 7 of 7 with externally supplied
dry-run pins, displaying 1.17 libyears in that run. Those observations
motivate the fallback. The earlier explicit workflow and converter proposal
are recoverable at commit `0d8f04e0287b249392116e0e7f9041cf44664af5`.
The RAM-disk and general containment work remain closed.
[Planning disposition](plan.md)

## Static precedence and eligibility

- `--no-python-resolution` suppresses resolver probes and launch. The explicit
  `--resolved FILE` option also suppresses the fallback for the entire Python
  source, even for partial, incompatible or empty snapshots. Existing snapshot
  conflict, precedence and filesystem-error behavior still applies. Static-only
  scans still make ordinary registry requests for measurable evidence.
- Evaluate the trigger from the Python result alone. A supported, readable
  declaration source must contain at least one eligible missing version and
  have zero measured Python dependencies. For this first slice every admitted
  declaration must lack an exact version. Any exact pin keeps the scan on the
  static path, even if the pin's date or registry lookup fails. An empty or
  undiscovered source, or a registry or date failure by itself, cannot trigger
  pip. Independent ecosystem results do not affect the trigger.
- Admit a stable copy of the existing direct Python declaration source (root
  `requirements.txt` or the supported direct-file input). The first slice
  accepts only distinct normalized bare names and names with simple
  numeric-dotted minimums supported by the snapshot compatibility check.
  Decline the entire fallback on duplicate identities, conflicts, includes,
  unsupported syntax or evidence of direct URLs, local paths, VCS, editable
  inputs, private or extra indexes or other nonpublic sources. Preserve
  unchanged source discovery, original unmeasurable rows and the direct count.
  Limit resolver input to 1 MiB and generate it from the admitted declarations
  only. Never hand pip the checkout, its requirements path or its
  configuration. If the declaration
  bytes change before acceptance, discard the proposal.

## Public comparison and preventive boundary

Eligible named inputs may be queried on public PyPI by default, including
names discovered through transitive metadata during resolution. A bare name
can be private or match a public namesake. The preview assumes a public
comparison for eligible names. It establishes no private package identity or
acquisition history. Keep explicit private, local, URL-based and unsupported
sources out of the preview and its PyPI comparisons. A dependency without an
eligible public comparison has an unmeasurable reason and no age. Zero
libyears is an actual comparison result.

Authorize only verified HTTPS on the default HTTPS port to public
`pypi.org` for index/metadata and `files.pythonhosted.org` for PyPI-linked
wheel/metadata retrieval. No private or local address, proxy, extra index,
TLS downgrade, user credentials or inherited resolver source settings.
For every destination, including redirects and transitive links, check scheme,
host and port before DNS lookup. Connect only to a checked public address and
verify TLS before sending the request. Before pip opens or downloads a candidate
or invokes a source/build/VCS helper, reject direct-reference and unsupported source
semantics, including local candidates that never use HTTP. These requirements
apply to resolver-reachable paths, including any helper paths enabled in the
supported configuration.

A finished report is a second gate. It can reject evidence from an off-policy
selection, but cannot undo contact. An index setting, a dedicated venv and
wheel-only flags do not enforce the boundary, and an HTTP guard alone cannot
deny local candidate preparation. If preventive destination **or** source
control is unavailable for the selected resolver configuration, decline before
launch with `resolver_boundary_unavailable`. If the control refuses a source
or destination during a run, abort and discard the entire proposal. The
current dedicated venv establishes report format eligibility. No preventive
mechanism for this configuration has been demonstrated.
[Redirect and source findings](plan.md#e1--redirect-admission-must-occur-below-request)

## Bounded attempt and snapshot reuse

Begin with the separately provisioned CPython 3.11.0 / pip 25.3 resolver
venv. Do not provision, upgrade, discover alternate pip installations or
load project Python code during a scan. Run the trusted venv's pip outside the
checkout, with generated requirements in private temporary storage, no
ambient pip configuration, public PyPI as its sole index, normal verified
TLS, and dry-run, ignore-installed, wheels-only, no-input and no-cache
behavior. Never intentionally install target dependencies, run a build
backend or execute target code. The venv separates Python packages. The
resolver still runs with the caller's OS permissions.

Allow one joint attempt, without wrapper retries, under a 120-second wall
timeout from launch. Stop and reap the owned child on timeout or cancellation.
Clean up owned temporary files before accepting a proposal. On failure or
incomplete cleanup, discard the proposal and report a sanitized reason.
Keep raw reports, URLs and logs out of normal output. This slice uses
temporary files and a timeout. It makes no claim of a hard scratch quota,
general OS confinement or aggregate transfer, CPU or memory enforcement.

After successful exit, accept only a complete format-1 wheel report up to 8 MiB
with unique normalized package identities, public wheel artifact origins,
and one compatible selection for each admitted direct name. Refuse malformed,
ambiguous, direct-URL or off-policy entries. Use the existing name
normalization and compatibility checks. Pass only eligible direct pins to the
existing snapshot measurement path with preview attribution. Transitively
selected names never add dependencies, count toward coverage, or trigger
Libyears age lookups unless independently declared in the target. The user
supplies no intermediate file. Keep the current PyPI date policy and metric
arithmetic. If no comparison can be made, preserve the static findings and
report the reason. If comparison is partial after accepting the proposal,
measure only completed comparisons and keep the remaining direct rows visible
as unmeasurable. Sibling results remain available throughout.

## Output and minimum verification

Label recovered ages and any Python or repository totals using them **Fresh
resolution preview** in ordinary output. Show resolver Python, platform and
pip version and the public index policy. User documentation and ordinary
output accompanying a preview must disclose that eligible direct and
transitive names may be sent to public PyPI by default and a private name can
match a public namesake. The preview describes what pip would select in that
environment at scan time. It does not establish installed, deployed or locked
versions. An eligible but unavailable, refused or failed attempt leaves the
static findings visible with a short reason.

Use schema 4 when shipping the fallback because ordinary aggregates can now
include preview ages. Keep the existing fields and summary arithmetic, use
`version_source: "fresh_resolution_preview"` for recovered rows, and disclose
preview participation in affected summaries and the same resolver context.
Keep exact and explicit-snapshot attribution unchanged. Do not duplicate
aggregates or expose a raw resolver report.

Before implementation approval, commission only a focused, offline
source/destination feasibility check on the named venv. Use controlled input
and independent effect observation on the actual supported launch path.
Exercise an off-policy redirect and a separate transitive remote URL before
DNS or contact, and a transitive local candidate before open or execution.
Verify that an allowed hostname only connects to a checked public address
and sends the request after TLS verification, using offline observations of
those decisions. Demonstrate refusal before launch when either control is
unavailable. A mock report or after-the-fact filter is insufficient. The old
general containment experiments are outside this gate.

When implementing under a separate grant, use offline fixture reports and
mocked registry dates to verify recovery from a zero-measured Python scan,
unchanged direct count, no transitive age lookup, visible preview labels in
human and JSON output, the user-facing disclosure, and a true zero comparison. Exercise exact pins,
explicit snapshots, static-only, existing measurements and registry-only
failure as no-launch cases. Check that refusal, timeout, malformed reports,
missing comparisons and no boundary preserve the original findings, with
no false zero. No fixed coverage or numeric total from the metrics demo is
required.
