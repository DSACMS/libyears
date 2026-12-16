# Feature 009 — Automatic static-first Python fresh-resolution preview

## Decision and scope

Run 009-0011 selects one ordinary Libyears invocation. Discover and measure
statically first. When a supported Python source yields zero measurements
because its declarations lack exact versions, try one wheel-only
fresh resolution and feed validated pins internally to the existing Python
snapshot measurement path. Run 009-0027 selects Libyears-owned admission
and retrieval with maintained libraries for metadata and resolution.
In run 009-0028 the human selected one normal installation that includes
the resolver dependencies. An eligible ordinary scan tries the preview
automatically, with no separate resolver setup, interpreter selection,
conversion, pin file, per-scan approval or installation prompt.
Running directly from a source checkout still supports static scanning
with only the standard library. The explicit `--resolved FILE` interface
remains available. The maintainer [approved this installed slice for
release](release-validation.md) after installed C2 and cold live acceptance.
Run 009-0040 extends that preview to a trusted Libyears checkout invoked
from its root with both pinned libraries in the qualified virtualenv.
The reviewed optional-tooling predecessor
is preserved at local commit `97516f9682372f574934ed738a99e95af620f443`.

The [metrics demo](evidence.md#what-the-evidence-establishes) measured 0 of 7
direct Python dependencies statically and 7 of 7 with externally supplied
dry-run pins, displaying 1.17 libyears in that run. Those observations
motivate the fallback. The earlier explicit workflow and converter proposal
are recoverable at commit `0d8f04e0287b249392116e0e7f9041cf44664af5`.
The RAM-disk and general containment work remain closed.
The [owned prototype](evidence.md#run-009-0026--metrics-fresh-resolution-preview-completed)
later replayed a 28-package graph and measured the same seven direct rows.
[Implementation plan](plan.md#run-009-0028--installed-resolver-slice) · [Task graph](tasks.md)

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
  the preview. Independent ecosystem results do not affect the trigger.
- Admit a stable copy of the existing direct Python declaration source (root
  `requirements.txt` or the supported direct-file input). The first slice
  accepts only distinct normalized bare names and names with simple
  numeric-dotted minimums supported by the snapshot compatibility check.
  Decline the entire fallback on duplicate identities, conflicts, includes,
  unsupported syntax or evidence of direct URLs, local paths, VCS, editable
  inputs, private or extra indexes or other nonpublic sources. Preserve
  unchanged source discovery, original unmeasurable rows and the direct count.
  Limit resolver input to 1 MiB and pass only the admitted declarations
  and selected runtime context. Keep target paths and configuration out
  of the resolver. If the declaration bytes change before acceptance,
  discard the proposal.

## Public comparison and preventive boundary

Eligible named inputs may be queried on public PyPI by default, including
names discovered through transitive metadata during resolution. A bare name
can be private or match a public namesake. The preview assumes a public
comparison for eligible names. It establishes no private package identity or
acquisition history. Keep explicit private, local, URL-based and unsupported
sources out of the preview and its PyPI comparisons. A dependency without an
eligible public comparison has an unmeasurable reason and no age. Zero
libyears is an actual comparison result.

Authorize only verified HTTPS on port 443 to public `pypi.org` for
Simple listings and PyPI age metadata, and `files.pythonhosted.org` for
sidecars explicitly advertised by admitted wheel records. Libyears
admits the exact scheme, role-specific host and path, and port before
DNS. It dials a checked public address and verifies TLS against the
approved hostname before sending HTTP. Reject redirects, proxies,
private or local addresses, TLS downgrade, credentials, ambient resolver
configuration, alternate indexes, and direct references. Reject
unsupported candidate origins and active dependencies with unsupported
source semantics before contact or file access. Restrict the resolver
to wheel Core Metadata with an advertised SHA-256. Never download the
target wheel, build a distribution, or run target code.

Verify each sidecar digest before parsing, bind its normalized name and
version to the wheel, and require compatible wheel tags and every
declared Python constraint. `Requires-Python` is optional. Validate
framing, format, identity, and dependencies strictly, including markers
and extras semantics within the supported slice. Recognized metadata
fields irrelevant to resolution, provenance and measurement may produce
bounded diagnostics without rejecting a candidate. Refuse unknown
fields or malformed relevant evidence. A source or destination refusal
aborts the whole attempt. If either preventive control is unavailable,
leave the static result visible with `resolver_boundary_unavailable`
and decline before worker launch or any preview lookup.

## Bounded attempt and snapshot reuse

A normal installation includes supported `packaging` and `resolvelib`
in the same interpreter environment as Libyears. The first supported
preview configuration is specified in the
[installation plan](plan.md#normal-installation). When resolver capability
is missing or incompatible in either layout, preserve the static result
and give a concise reason when the preview would otherwise be eligible. Static scanning stays standard-library-only.
A scan never provisions interpreters or installs, upgrades or downloads
tooling.

Allow one isolated attempt under a 120-second wall timeout from worker
launch. Bound response reads and refuse failed requests without automatic
retries. Stop and reap the worker on timeout or cancellation. If
resolution, the preventive boundary, the worker protocol or required
cleanup fails, discard the proposal and report a sanitized reason.
An ordinary age lookup or date failure after graph closure is local
to that direct row. Keep raw metadata, URLs and logs out of normal output.
The attempt has no total request-count quota. The attempt deadline and
per-request limits do not imply a general process, transfer or storage
quota.

Require a complete wheel-metadata graph with unique normalized package
identities and compatible selections for every admitted direct name.
Use a versioned Libyears reply bounded to 8 MiB, with only validated
direct selections and their comparison evidence crossing back to the
scanner. Validate that reply and the original input before acceptance.
Pass only the direct pins to the existing snapshot measurement path
with preview attribution. Transitively selected names add neither rows
nor age requests unless independently declared. Keep the PyPI release-date
policy and metric arithmetic. If no comparison can be made, preserve
static findings and report the reason. For a complete, accepted graph
with some unavailable comparisons, measure only successful direct rows
and keep the rest visible. Sibling results remain available throughout.

## Output and minimum verification

Label recovered ages and any Python or repository totals using them **Fresh
resolution preview** in ordinary output. Show the resolver Python and
platform, the packaging and resolvelib versions, and the public index
policy. User documentation and ordinary
output accompanying a preview must disclose that eligible direct and
transitive names may be sent to public PyPI by default and a private name can
match a public namesake. The preview describes selections by the
Libyears-owned provider for that interpreter and platform using the
admitted public metadata. Installed, deployed and locked versions require
separate evidence. An eligible but unavailable, refused or failed attempt leaves the
static findings visible with a short reason.

Use schema 4 when shipping the fallback because ordinary aggregates can now
include preview ages. Keep the existing fields and summary arithmetic, use
`version_source: "fresh_resolution_preview"` for recovered rows, and disclose
preview participation in affected summaries and the same resolver context.
Keep exact and explicit-snapshot attribution unchanged. Do not duplicate
aggregates or expose a raw resolver report.

Use the retained metrics graph as the main offline acceptance fixture.
Verify that a fresh normal installation acquires both resolver libraries
and that an ordinary invocation from that installation uses the retained
metrics evidence. Repeat from the checkout with both pins and no installed
Libyears distribution, then verify the static path without either library.
Through the normal CLI, verify static precedence, the complete graph,
direct-only coverage and age lookups, preview attribution in ordinary
and schema 4 JSON output, disclosure, and a true zero comparison.
Exercise missing or incompatible tooling, exact pins, explicit snapshots,
static-only, registry-only failure, and existing Python measurements.
Require independent offline observations of allowed public address
binding and hostname verification before HTTP, plus refusal of
redirects, transitive remote references, local candidates, and unavailable
controls before prohibited effects. Exercise timeout, malformed replies
and incomplete comparisons, preserving appropriate static findings.
Recorded versions and totals are fixture assertions. Live selection,
coverage and totals may differ.
