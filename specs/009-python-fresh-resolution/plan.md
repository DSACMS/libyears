# Feature 009 — Planning disposition

## Run 009-0028 — Installed resolver slice

**Disposition at planning time: DEFER pending implementation authority.**
For the subsequent approval of the implemented slice, see the
[release decision](release-validation.md). The human selected a normal
installation that includes the owned preview dependencies. The
[reviewed 009-0027 design](reviews.md#run-009-0027--owned-resolver-contract-and-plan)
governs the retrieval, safety and measurement path. This revision
replaces its optional setup. The
[completed metrics run](evidence.md#run-009-0026--metrics-fresh-resolution-preview-completed)
supplies the main offline witness. [Implementation tasks](tasks.md)

### Normal installation

Today the supported route is a Git checkout or source archive and
`python -m libyears PATH` from its root. There is no Python build
manifest or installer workflow. Add one root `pyproject.toml` for a
pure-Python package. Use setuptools via `setuptools.build_meta` and
standard project metadata. Ship the existing `libyears` package,
including owned worker modules, and retain the repository LICENSE and
the applicable Maven-derived Apache LICENSE and NOTICE in the built
wheel. Set the build-only floor to setuptools 77 for standard
license metadata. Explicitly include the existing flat `libyears`
package and the three license files, and exclude unrelated files
and private replay evidence. Verify the wheel produced from staged
source. A separately distributed sdist is outside the first slice. Use the distribution name
`dsacms-libyears`, the existing import name `libyears`, and
`Requires-Python >=3.11`. Use a distinct development version for local
acceptance and follow release authority for a public version or index.
No publication, PyPI name claim, new installer or console command is
needed. [Project metadata](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/)
· [Setuptools packaging and license files](https://setuptools.pypa.io/en/stable/userguide/pyproject_config.html)

From trusted Libyears source, one `python -m pip install .` installs
Libyears and both resolver libraries into the user's normal environment.
Run `python -m libyears PATH` with that installed Python from outside
the source checkout. No resolver extra, separate setup, or interpreter
selector is exposed. Declare `packaging==26.0` and `resolvelib==1.2.1`
as the two normal project dependencies. They are lazy runtime imports
on the preview path. Keep the direct-checkout static path and its
standard-library-only test environment. The package metadata is for
installation and is outside dependency discovery for a scan.
[Regular local installations](https://pip.pypa.io/en/stable/topics/local-project-installs/#regular-installs)

Qualify the first installed preview on a standard non-editable install
in the same trusted CPython 3.11 macOS arm64 environment used to run
Libyears. Use a regular venv for the acceptance witness and verify the
wheel layout and local import origins. Other Python/platform or
installation layouts keep the static behavior until their resolver and
boundary checks are qualified. Test the installed layout using the
hash-verified universal wheels retained from 009-0023 for packaging and
009-0017 for resolvelib. Do not infer platform support from universal
wheel tags.

After the static trigger passes, qualify the normal installation before
worker launch. Bind Libyears and its resolver dependencies to the
running interpreter's owned installation. An uninstalled checkout
takes the static path. Do not search alternate interpreters, user
sites, current directories or target paths. Validate the platform, fixed
venv-local site-packages location, supported distribution versions and
import origins. Use a fixed owned worker entered with `-I -S -B` and
absolute trusted code and tooling paths, from a private working directory.
Pass a sanitized bounded protocol with no inherited Python import or
resolver configuration and no target paths. Use only the trusted Libyears
source or installed package and that venv's known site-packages in the
worker's import search. Missing tooling, unsupported layouts, wrong
versions, or missing controls end in static findings before preview DNS.
Exercise that path with path shadowing and unsupported-layout fixtures.
Preserve the existing verified TLS trust policy and avoid exposing trust
locations. No ambient package search or installer runs during a scan.
The parent qualifies trust with the existing Python precedence:
explicit `--ca-bundle`, Python default trust including authorized
`SSL_CERT_FILE` or `SSL_CERT_DIR`, then the pip-bundled CA fallback
when applicable. Pass only the selected trust inputs in the bounded
private worker control message. The child constructs a verified context
from those inputs without inheriting the trust variables or
rediscovering a pip bundle from `sys.prefix` under `-S`. No trust
path appears in output.

To upgrade, verify the proposed artifacts and build tooling, and
record exact versions and hashes in the offline installation witness.
Update the runtime dependency pins and worker support check together.
Test a fresh installation from trusted source using a verified local
wheelhouse for the build backend and both runtime dependencies. The
implementation grant must cover an approved exact setuptools wheel
with recorded source and SHA-256. The retained resolver wheels do
not establish build tooling. If the build wheel is absent, obtain
separate bounded authorization for its approved source before the
offline install check. Keep dependency processing enabled and assert
the installed distribution versions and origins. Then run the retained graph, negative metadata,
transport effects and source-checkout static cases before review.
This qualifies the pair and installed layout together. A scan never
downloads tooling.

### Implementation order

1. **Own the PyPI path and admission.** Start at the registry boundary.
   Reuse verified trust selection and the existing numeric-public-address
   dial and HTTP framing patterns where their policy applies. Use fixed
   Simple and direct-age endpoints, exact advertised sidecar URLs, checked
   public peers and verified hostname TLS before any HTTP. Refuse
   redirects and alternate or local candidate sources before effects.
   There is no archive, proxy, auth, automatic retry or package-manager
   route. Preserve bounded reads and existing release-date selection by
   supplying the owned transport to the PyPI date adapter. Propagate a
   terminal policy veto separately from ordinary lookup failure.
   The latter can map to a per-row registry failure after graph closure.
   A preventive refusal must abort the attempt even during age comparison.
   A rate-limit response stops further requests in the attempt.
2. **Complete the provider and owned worker.** Depends on step 1.
   Reuse the public `packaging` metadata, requirements and tag APIs and
   `resolvelib` provider interface. Admit stable, non-yanked compatible
   wheels newest-first, with deterministic supported-tag preference,
   strict link and digest binding, and one attempt-local cache. Refuse
   ambiguous or unsupported metadata. Keep the prototype's limited
   dependency semantics: evaluate markers in the chosen environment
   with no extras selected, refuse active extras or direct URLs, and
   enforce named version constraints throughout. Exclude malformed
   candidate `Requires-Python` rows without interpreting them. Enforce
   every declared Python constraint and compatible tags even when the
   optional field is missing. Use an explicit classification for
   irrelevant-field diagnostics. Start with the demonstrated legacy
   `License-File` mismatch and strictly validate the remaining parsed
   metadata without rewriting the digest-bound bytes. Reject unknown
   fields and unclassified errors. Keep diagnostics bounded and omit
   raw content. Acquire ages only after verifying the full graph and
   only for accepted direct pins. Return a bounded versioned reply
   containing one row per admitted normalized direct name and exact
   selected version. Each row carries typed date facts for that exact
   pair or an allowlisted comparison failure. Reject extra, missing,
   duplicate, mismatched or malformed rows at the parent boundary.
   Use the existing owned-worker supervision patterns where appropriate
   for timeout, cancellation, and cleanup. This is trusted-tooling
   isolation.
3. **Wire the normal CLI and attribution.** Depends on step 2.
   Capture the Python baseline in the ordinary scan path and gate the
   preview before touching tooling. Recheck declaration bytes and
   validate the reply before feeding direct pins and direct comparison
   results to the snapshot measurement path as in-memory values.
   Preserve all precedence and failure behavior in the revised
   specification. Use the same preview state in ordinary rendering
   and schema 4. Schema 4 is the output version for all scans in the
   release, including static-only scans. Add
   `version_evidence.pypi.fresh_resolution_preview` when Python is
   present, with a `status` of `not_attempted`, `unavailable`, `failed`,
   `complete` or `partial`. Include a sanitized `reason` for unavailable
   or failed attempts and a `context` for a qualified attempt (Python,
   platform, tool versions and public index policy). Complete means
   comparisons for every accepted direct row. Partial means some
   direct comparisons succeeded after graph closure. Zero successful
   comparisons means failed. Set `contains_fresh_resolution_preview`
   in the repository and Python summaries when each contains at least
   one recovered row, and tag only those rows `fresh_resolution_preview`.
   Leave explicit snapshot attribution and external path fields for
   supplied snapshots. Preserve siblings and the direct denominator.
   Document the normal install, dependency-free checkout, static-only
   override, disclosure and resolver-time meaning.
4. **Verify the first release slice.** Depends on step 3. Run the
   deterministic offline cases below and full regression suite. Verify
   candidate identity, clean normal installation, and upgrade verification.
   A separately authorized cold smoke can measure elapsed time and
   request volume on qualified tooling. Keep that evidence separate from
   the offline regression. The 68 observed requests span multiple
   experiment runs. They set neither a product quota nor a cold latency
   estimate. Report timing and request roles if cold evidence is later
   collected.

### Offline acceptance

Use the retained 009-0026 declarations, verified response bodies and
receipts as the main end-to-end fixture. Derive a replay set keyed by
the requested admitted URL and role with frozen hashes. Keep the
original evidence private and use a sanitized, authorized fixture or
reproduction manifest for committed tests. An unexpected URL fails
the replay. Exercise the installed ordinary module entry point with one dependency declaration
source and the npm sibling. An out-of-distribution test harness enters
the installed `libyears.__main__` with the ordinary path-only arguments.
It supplies a test-only worker launcher when needed so the lowest-level
transport effects can be substituted inside that test worker. Use the
real protocol, resolver, trigger and measurement with network effects
denied. The actual production isolated launch and preventive effects
have a separate required witness. No replay CLI option, environment
variable, configuration or protocol field may ship. Also check a plain
source-checkout scan in a clean interpreter without the two libraries. With the captured evidence the expected
graph has 28 packages, coverage moves from Python 0/7 to 7/7, only
seven direct names reach age lookup, and pandas accounts for the
displayed 1.17 libyears while the other six rows are true zeroes.
Check pin identity, direct row counts, sibling isolation, source
attribution, summary labeling and disclosure. Reproduce the
`License-File`, invalid historical pylint `Requires-Python`, and
compatible pytz with omitted `Requires-Python` decisions. Keep
malformed dependency, unknown metadata, digest and identity negatives.

Use small companion fixtures for static-only, explicit empty or
incompatible snapshot precedence, exact pins, a date failure on an
exact pin, absent or incompatible tooling, and unavailable preventive
controls. Observe no preview launch or lookup in those cases, including separate
source-control and destination-control unavailability fixtures. Exercise
explicit, default and pip-bundled trust through the normal CLI and
qualified worker under its sanitized launch. Verify that an ordinary
direct age failure preserves another successful row while an age-path
policy refusal discards the entire preview.
Drive the same production transport and effect boundaries offline
using instrumented DNS, socket, TLS and file/launch seams. Require
the approved numeric public dial and verified hostname before HTTP.
Prove redirects, off-policy links, transitive direct URLs, local
candidates and bad DNS/TLS stop before the prohibited effect.
Test cancellation, timeout, oversize or malformed worker replies,
input mutation and partial or absent age evidence with no false
coverage or zero. No transitive names should enter the metric.

### Review and release boundary

Review the installation delta against the revised specification and task
graph in one frozen review, preserving the approved resolver and
validation boundaries. The shippable slice uses the installed
automatic preview and source static fallback together. Task execution
requires a separate grant. The graph includes a preventive-effect
checkpoint before activation and offline installed convergence before
shipping. Production release and publication remain separate gates.

## Historical planning record

The following dispositions document earlier research and gates.

### Current disposition — static-first automatic preview

**DEFER.** Run 009-0014 records the human decision to park automatic Python resolution.
The human declined the pinned pip 25.3 worker because maintaining private
hooks across pip, Requests and urllib3 costs too much for this feature.
The pinned-worker proof is off the queue. The [approved specification](spec.md)
remains the reference for any future candidate. Independent review approved
the design record and its stopping decision. No production prevention
mechanism was established or shipped.

The goal is one ordinary invocation that recovers missing Python versions
when a maintainable path exists, preserving static precedence and direct
scope. Today scans use static version discovery and accept supplied version
evidence through `--resolved`. An external preview snapshot describes
selections in its resolver environment at the time of the preview. The
standalone converter is retired as a shipping requirement.

Reopen only on a concrete candidate that can enforce the approved source and
PyPI destination policy before contact or file access without Libyears
maintaining version-pinned private pip hooks. Evidence worth evaluating:

- A documented, maintained interface or policy boundary, with a named
  supported configuration, clear ownership and a credible upgrade path.
- A reproducible named-root and transitive-wheel preview, plus offline
  observations that disallowed requests and redirects stop before DNS or
  connection and unsupported direct, local or finder-created sources stop
  before open, fetch or execution. The allowed path should show checked
  public address binding and hostname-verified TLS for
  `pypi.org` and `files.pythonhosted.org`.
- Observable refusal before launch and preserved static findings when
  either preventive control is unavailable. Report validation or injected
  request order alone cannot establish this boundary.

A qualifying candidate would return to human selection and separately
authorized review. There is no active Feature 009 proof or implementation
gate. General P5 containment and RAM-disk work remain closed.

The frozen reviewed plan and prior status are recoverable from
`2fd4c8f62d76a47820e33d5ac7c9d1d89d757678`. The earlier automatic
specification remains at `c9dc5d2b3e1164c95b4c5f01beec07d1b5b3bf47` and
the explicit-preview proposal remains at
`0d8f04e0287b249392116e0e7f9041cf44664af5`.

## Run 009-0013 — Pinned worker design

**Historical record.** Run 009-0014 declined this design. Its proposed
proof and decision below describe the earlier gate.

**Scope.** One trusted worker on the existing CPython 3.11.0 / pip 25.3
venv. Select a Libyears-owned subclass of pip's private `InstallCommand`
directly with fixed dry-run options and admitted named roots from private
scratch. The worker supplies its session and resolver through
`_build_session` and `make_resolver`. A normal pip executable invocation
cannot substitute for this command. Keep the [009-0012 harness results](evidence.md#run-009-0012--offline-source-and-destination-feasibility)
as call-order evidence. The new probe checks only the vendored pool and TLS
composition seam. The following design has no integrated enforcement proof.

### Destination and real connection

- Provide one HTTPS adapter on the owned `PipSession` and remove the default
  HTTP, HTTPS and file adapters. Leave no alternate mounts, proxy manager,
  ambient authentication, extra indexes, version check or fallback session.
  Set Requests' `trust_env` false and replace pip's `MultiDomainBasicAuth`
  with an inert handler before any request preparation. pip's handler can
  consult netrc independently of `trust_env`. Keep Requests' response
  streaming. The adapter's `send` checks scheme, hostname, port and exact
  URL admission before asking for a pool. The owned worker registers only
  Simple index URLs derived from admitted named requirements and exact
  wheel URLs and derived metadata sidecars admitted by the candidate gate.
  The adapter refuses proxies, tunnels, unverified TLS, credentials and
  unexpected protocol settings.
- For this design, refuse redirects before returning their responses to
  Requests, even when the Location names an approved host. Pinned Requests
  copies prepared requests without arbitrary role state. A blanket refusal
  avoids depending on that copy or inferring authority from a Location.
  The offline proof must exercise both foreign-host and approved-host
  wrong-role redirects and verify no second request. Practical yield would
  need to be established with this restriction.
- A policy refusal marks the worker permanently refused and raises a
  distinct terminal error through the command boundary. Every remaining
  guarded operation stops on that state, and the worker discards any report.
  An ordinary connection or TLS exception is insufficient for policy refusal
  because pip can skip a failed source and continue. Verify the terminal
  refusal with a fixture where another candidate could otherwise succeed.
- Use Requests' vendored `HTTPAdapter.init_poolmanager` to assign a per-manager
  urllib3 `HTTPSConnectionPool.ConnectionCls`. In the owned connection class,
  replace only the private `_new_conn` dial. Resolve the approved host at
  port 443, classify the answers, choose a checked public address, and pass
  its numeric socket address directly to the dial with no second hostname
  lookup. Keep the URL and the connection's HTTP/TLS identity as the approved
  hostname. The inherited HTTPS `connect` performs certificate and hostname
  verification and uses that hostname for TLS SNI. Fail closed on bad
  verification or unavailable approved trust and send no request. Pool reuse
  stays within that hostname and verified policy. Reject fallback to the
  default connector.
- Reuse the check-and-dial pattern from
  [Maven's owned connection](../../libyears/maven_http.py), independently of
  its fixed host, response framing and registry policy. Use the existing
  verified trust selection where it fits. The JSON registry transport is
  purpose-built and cannot stand in for pip's streaming adapter.

### Source admission

One policy covers two different inputs: a dependency declaration must be a
named requirement without a URL, and a finder-selected artifact must be an
admitted wheel link from the fixed public index. Keep pip's own handling of
named transitive constraints and compatibility. A policy refusal aborts the
attempt, before candidate construction can lead to fetch, file access or a
build.

| Path in the pinned implementation | Required interception and reasoning |
| --- | --- |
| Generated roots | Admit and normalize them before invoking pip. Give the worker a fixed input with no directives, direct URLs, constraints files or arbitrary CLI options. The existing declaration and snapshot checks remain outside pip. |
| Transitive metadata | In the command's resolver construction, supply a checked requirement-construction callback to `resolvelib.Resolver`. `Resolver` passes it into its private `Factory`; `Factory.make_requirements_from_spec` uses it before constructing an install requirement. Parse the requirement with the pinned parser and refuse direct URLs before pip's normal constructor runs. |
| Finder results | Wire the same source policy to the owned factory's private `_make_base_candidate_from_link`, before it constructs a `LinkCandidate` or `EditableCandidate`. `PackageFinder` returns links and the factory's `_iter_found_candidates` sends selected links through `_make_candidate_from_link` to this common method. The tested metadata hook from 009-0012 never sees that route. Refuse local, direct-reference, editable, non-wheel and off-policy candidate links before preparation. |
| Rewrites and alternate preparation | Pass no wheel cache to the resolver. `LinkCandidate` otherwise may replace an admitted origin with a local cache link before preparation. Use a fixed remote index and no find-links, ambient config, constraints, installed candidates, legacy resolver, build or helper routes. Keep the prepared artifact/metadata requests on the owned session. Review these route exclusions on the exact command; an unaccounted path fails the design. |

The finder can inspect normal index listings without making every listed
sdist a candidate to prepare. Keep its normal wheel eligibility filtering.
The admission gate covers selected candidate links before effects and protects
preparation even when an HTTP-only guard would never see the source. The
finished format-1 report still undergoes its separate validation. Reuse the
existing Libyears snapshot name and compatibility checks for admitted direct
pins after cleanup.

### Prelaunch refusal and decisive proof

Before any pip launch, the parent validates the supported pair and its pinned
integration manifest without importing pip. The manifest must cover the
trusted launcher, effective fixed options, connector and source bindings,
and the installed bytes and runtime expected for those bindings. An
unknown or incompatible manifest entry fails closed. At worker entry verify
that those exact bindings are installed before calling the pinned
`InstallCommand`; never fall back to stock pip.

| Offline case | Independent observation |
| --- | --- |
| Adapter absent, then adapter incompatible | With the source gate present, a spawn observer records no resolver-worker invocation and no pip entry; the same static rows and counts render with `resolver_boundary_unavailable`. |
| Candidate gate absent, then candidate gate incompatible | With the adapter present, the same spawn and output observations hold. Vary the candidate gate separately from the adapter. |
| Both controls available in a qualified launch | Start with one named root and wheel transitive. Observe no next request or destination DNS for a foreign or wrong-role approved-host redirect. Witness a checked numeric dial and matched hostname and trust before HTTP. Exercise a bad DNS answer and a TLS mismatch and observe refusal before the respective dial or request. Independently observe no open, download or helper for a refused finder link or transitive local or remote direct reference. Observe no credential lookup during preparation and no usable report after a refusal when an alternative candidate could otherwise succeed. Check dry-run report acceptance and unchanged direct scope on the positive case. |

The positive connection boundary can be checked offline with controlled DNS
answers, an independent numeric dial observer and local test TLS material for
matching, wrong-name and untrusted certificates. A simulation can show call
order and the TLS arguments. It cannot demonstrate peer verification or
route coverage on a real adapter. The [009-0013 connector witness](evidence.md#run-009-0013--pinned-worker-design-evidence)
started no resolver and exercised neither prelaunch case.

### Maintenance decision

This avoids process-wide monkey patches by keeping bindings instance-local,
but still owns private interfaces across three components: pip's injectable
command/resolver and two source-ingress paths, vendored Requests' adapter and
redirect behavior, and vendored urllib3's pool and dial internals. No supported
pip plugin hooks bind this composition. Matching `pip --version` alone cannot
establish it. A maintainer must bind and inspect the relevant module bytes,
method signatures and call ordering, fixed option effects, resolver/finder
routing, cache substitutions and alternate sessions, the vendored trust and
pool behavior, and the Python/TLS runtime. A pin change requires repeating
this source and effect review and the bounded offline proof before enabling
the new pin. The retained source hashes identify inspected files only.

**Decision required.** Accept ongoing ownership of that pinned integration
and separately authorize only its focused offline proof, or keep automatic
resolution deferred and retain the existing static and explicit snapshot
workflow. Do not relax the approved source or destination policy. A passing
proof returns to technical planning and review. Production implementation
requires separate authority. General P5 containment and RAM-disk work remain
closed.

## Historical architecture feasibility disposition

## P0 — Disposition and authority

**ARCHITECTURE BLOCKED. No implementation-ready plan or supported resolver
configuration was established for automatic execution.** The specification was
unchanged during the original feasibility pass. Run 009-0007 revises the
scratch contract and updates the open P5 gate below.
The reason is missing evidence for a combined preventive boundary around pip,
not an assertion that such a boundary is impossible. An always-declining resolver
would not satisfy this feature's useful-result requirement.

Run009-0002 is a closing, approximately30-minute planning/review pass, starting
2026-12-07T21:51:27Z at verified HEAD
`58f85df33263f64536a35b7bf67aba21bdd19ce4`. The human authorizes technical planning,
one fresh architecture review, relevant local tooling inspection, bounded official
reference retrieval and controlled offline feasibility probes. No production
implementation, live resolution, target checkout access, package installation or
publication. Experimental code and raw captures remain outside tracked files.
Read the final review disposition in [reviews.md](reviews.md).

Staged/unstaged tracked state started empty; untracked demo.sh and
libyears-demo.txt remain human-owned and excluded. The original009-0001 handoff
was located through the documented helper, validated and reconciled once, with
human-supplied telemetry attributed and original runtime qualifications preserved.
Neither missing prior credits_before nor current credits_before is inferred:
there is no supported no-intervening-work confirmation for this account boundary.

## P1 — Decisive question

Can a trusted pip subprocess be forced to obtain **every** candidate through an
admitted source path, make **every** network request through controlled verified
transport, and keep **all** file reads/writes and resource consumption within S4,
while still completing useful full wheel-only resolution?

Two layers are necessary:

1. **Semantic admission before source effects.** Admitted roots alone cannot
   authorize every index link, redirect or transitive Requires-Dist reference.
   A gate must reject local/directory/VCS/sdist/foreign candidates before any
   stat/open/download/preparation, including candidates introduced by metadata.
2. **Complete effects mediation.** An approved URL must also have pinned public
   destination addressing, verified TLS, bounded request/body behavior and no
   alternate socket/file/process path. Child scratch and memory/CPU need hard
   aggregate limits, not occasional monitoring or per-file substitutes.

The installed tooling and existing workers do not provide this combined boundary.
No public pip CLI flag or supported interception API was identified in the
inspected documentation that establishes it. A version-pinned private integration
is not ruled out, but its completeness must be demonstrated rather than inferred.

## P2 — Evidence actually obtained

Raw evidence is repository-associated local state, located with
`python3 tools/observation_handoff.py directory`, under `009-0002/`. It is not
committed. It includes the probe script, JSON results, copies/digests of the
five inspected installed pip source files and the reconciliation record.

The native environment inspected is **macOS/darwin, CPython3.11.0, pip22.3**,
selected by the running interpreter's installed distribution metadata. No other
interpreter, target virtualenv, package cache, pip config, credentials or trust
store was searched. Pip22.3 cannot qualify for the spec's stable report1 contract.
It is a call-path witness only, never a proposed supported production version.

### E1 — Redirect admission must occur below request()

A controlled adapter returns one synthetic302 from an approved public origin to
a reserved off-policy `.invalid` origin. No actual adapter opens a socket.
In pip22.3's vendored Requests:

| Probe | Adapter deliveries | Result |
| --- | --- | --- |
| Origin check in Session.request | Initial approved request and redirected foreign request | Initial-request guard misses the redirect. |
| Origin check in Session.send | Initial request only | The synthetic redirect is refused before adapter delivery. |

DNS/socket entry points were patched to fail the probe if called; observed calls0.
This demonstrates where a redirect check must operate for that call path, not
production transport containment. Calling an adapter/connection directly or using
another session still needs prevention; the positive send test proves neither
DNS pinning nor coverage of all pip execution paths. No HTTP/TLS server was run.

### E2 — HTTP mediation cannot govern local candidate preparation

Calling the installed pip `unpack_url` helper with a controlled file-URL wheel
link reaches its local branch without the HTTP downloader. A supplied hash-check
test double reads only the probe's own temporary sentinel file. The sentinel is
not a real wheel; no distribution is installed, built, imported or resolved.
This is a helper-level separation-of-paths witness, not an exploit of an admitted
ordinary scan. It proves a network-only guard leaves the local-candidate path
unaddressed if such a link reaches preparation.

The installed dependency constructor rejects a synthetic transitive file URL
when its parent's netloc is exactly files.pythonhosted.org. With explicit
`:443`, it constructs the local link instead. Both parent forms have the same
hostname and HTTPS port under the spec's origin policy. Nothing is fetched or
opened by that constructor probe. This is a narrow exact-netloc predicate result,
not proof that public PyPI serves such a dependency or that a complete resolver
run reaches the helper. It prevents treating pip's built-in origin veto as the
complete source-admission boundary without further qualification.

### E3 — Per-file size is not aggregate scratch enforcement

A separate native controlled child sets RLIMIT_FSIZE to4096 bytes, then creates
two3072-byte files successfully:6144 bytes total. This is intentionally tiny and
deleted immediately. Thus RLIMIT_FSIZE could not implement the then-approved
S4 total scratch-write limit. The same simultaneous allocation also exceeds
an occupancy cap scaled to4096 bytes. Polling directory size after writes
likewise would not be a hard
pre-consumption cap. No CPU/memory exhaustion or actual512MiB allocation was run.

Native inspection finds RLIMIT_CPU/AS/RSS/FSIZE, O_NOFOLLOW and descriptor-relative
open symbols on this interpreter. Symbol presence is **not** enforcement proof
for1GiB memory,60 CPU seconds across a tree, descendant prevention, aggregate
disk use or120s lifecycle plus cleanup. No such positive native claim is made.

### E4 — Supported-pip source comparison and primary references

Read-only official pip25.3 source inspection finds the same distinct
[candidate preparation branches](https://github.com/pypa/pip/blob/25.3/src/pip/_internal/operations/prepare.py)
and the same parent-netloc-conditioned
[transitive URL check](https://github.com/pypa/pip/blob/25.3/src/pip/_internal/req/constructors.py).
Its [session implementation](https://github.com/pypa/pip/blob/25.3/src/pip/_internal/network/session.py)
also has local-file adapter support. These are source-based observations, not
execution of25.3 or a claim that all private APIs remain identical. No release
range is certified from this comparison.

Pip's [programmatic-use guidance](https://pip.pypa.io/en/stable/user_guide/#using-pip-from-your-program)
treats its internals as changeable implementation details and recommends subprocess
CLI use. That makes a private integration a version-specific maintenance obligation,
not categorically impossible. Subprocess launch alone supplies no containment.

Python's [audit-hook guidance](https://docs.python.org/3.11/library/sys.html#sys.addaudithook)
explicitly warns against treating Python-level audit hooks as a sandbox. This
feature trusts installed pip; a warning about malicious code alone does not prove
the trusted-code design fails. Hooks could be defense in depth, but no complete
trusted call-path/native-extension mediation was established here.

[resource](https://docs.python.org/3.11/library/resource.html) is platform-dependent
and defines FSIZE per file. Its existence cannot supply a portable aggregate
resource contract. [Linux Landlock](https://docs.kernel.org/userspace-api/landlock.html)
offers filesystem restrictions and version-dependent port-based network controls;
port443 permission alone does not select approved hostnames/public IPs or constrain
HTTP redirects. [Windows jobs](https://learn.microsoft.com/en-us/windows/win32/procthread/job-objects)
offer process-group controls, not by themselves the required source/URL policy.
Those references identify candidate primitives, not tested support. Apple App
Sandbox documentation was retrieved but its accessible page required JavaScript;
no usable native CLI containment evidence was obtained from it. No entitlement,
sandbox profile, firewall, cgroup or host policy was inspected or changed.

## P3 — Candidate designs and why none is approved

| Candidate | Decisive gap |
| --- | --- |
| Ordinary pip CLI with a clean environment, wheel-only dry run and report checks | No demonstrated pre-effect destination/source interception. Report checks happen after effects. Flags do not enforce aggregate resources or filesystem access. |
| Private Session.request wrapper | Refuted for redirects by E1. |
| Private Session.send/adapter wrapper | E1 shows redirect refusal in one path, but E2 bypasses transport; direct adapters/native connections, DNS rebinding, local/private addresses and all sources remain unproved. |
| Version-pinned transport **and** candidate/metadata guards inside a trusted launcher | A plausible experiment, not substantiated architecture. Must establish exhaustive ingress before path stat/open/VCS/build and all effect paths, startup/config/auth reads, aggregate budgets and supported release signatures. No safe release range or such closure proof exists. |
| Child denied direct network plus an anonymous-pipe request broker in the parent | Separates authority without a new listening server, but requires demonstrated native denial and safe pip transport integration. Broker must validate every candidate/redirect and DNS result, pin the connected public IP while verifying the approved hostname, and bound all requests/bytes. Filesystem candidate admission and aggregate scratch occupancy remain separate requirements. Not prototyped or approved. |

A kernel filesystem allowlist alone cannot tell an authorized runtime module read
from an unauthorized candidate read of a file under that same allowed tree. A
semantic source gate is still required. Conversely, trusting a Python wrapper
alone requires an exact-release proof that pip never reaches an unguarded effect
path. Neither the trusted-pip assumption nor a mock success supplies that proof.
No hostile-pip threat model or new generic sandbox framework is introduced.

Existing Libyears reuse is limited and concrete:

- Maven's owned HTTP client validates public addresses and connects to the selected
  address with hostname TLS. Its fixed Maven host/path grammar and trust policy
  cannot be copied as a PyPI adapter or installed beneath pip without design/tests.
- Maven/NuGet supervisors supply examples of isolated interpreter launch, protocol
  validation, deadlines, process cleanup and private scratch. They supervise owned
  handlers; they do not restrict arbitrary child file/network effects or establish
  Feature009's aggregate scratch/memory/process-tree limits. No sibling changes.
- Existing Python discovery, snapshot precedence, conservative compatibility,
  registry-date policy and typed sibling results remain reusable only after a
  validated preview proposal exists. They supply no resolver containment.

## P4 — Support claims and deferred design

| Environment | Established | Not established / disposition |
| --- | --- | --- |
| Current macOS/CPython3.11/pip22.3 | Native isolated offline helper probes; tiny FSIZE witness; primitive presence | Report1 ineligible; no complete native controls; no production resolver support. |
| Any OS with pip25.3 | Official source comparison only | Not executed; no verified integration, resources, support range or useful yield. |
| Linux | Official Landlock capability descriptions | No native witness or delegated quota/cgroup prerequisites checked; no supported configuration claimed. |
| Windows | Official job-object descriptions | No native process/security/ACL/resource witness; no supported configuration claimed. |

All platforms retain the existing static product. Future inability to enforce a
required control must yield resolver_boundary_unavailable before resolution;
that refusal contract is not an acceptable substitute for establishing at least
one practical useful resolver configuration before implementation closure.

Because P1 remains open, do not decompose or approve the remainder as implementable
work. Preserve these exact next design obligations instead:

| Spec area | Required after decisive controls are substantiated |
| --- | --- |
| S1/S3 precedence and intake | Admit one stable declaration snapshot, preserve stronger pins/explicit snapshot outcomes; pass generated roots only and recheck original bytes. No target access was performed here. |
| S2 acceptance/revocation | Fix OS state locations and private atomic storage/locking. Bind receipt to canonical directory plus selected source; moves/copies/worktrees differ, ordinary edits/path reuse retain specified permission, revoke prevents future stale reuse. Do not substitute Git identity or content hashes. Verify concurrent updates cannot resurrect revoked state. |
| S4 trusted execution/trust | Select only the running interpreter's trusted installed pip in a supported closed range. Close environment/config/credential/cache/import and process escape paths; choose isolated scratch and verified shared trust without exposing paths. Startup reads and optional helper subprocesses require proof too. |
| S4 resources/cleanup | Demonstrate every fixed cap as consumed, including aggregate transfer bytes, scratch occupancy, memory and CPU, plus no tool descendants, termination/reaping and cleanup failure. Define native capability probe/refusal and safe receipt mutation failure. |
| S5 proposal | Report1 whole-proposal validation, identity/context/origin/root consistency, no automatic snapshot provenance laundering. Then retain proposed evidence separately from date-lookup success. |
| S6 integration | Add the separate resolver adapter/result to Python orchestration; preserve sibling source results. Use shared typed facts for visible ordinary preview/mixed aggregate labels and schema4 JSON. No source-population inflation or duplicate totals. |

## P5 — Exact open question and smallest resolving experiment

**Historical.** This experiment belonged to the superseded automatic workflow.
Run 009-0010 closed it. Run 009-0011 leaves it closed.

**Open question:** On one explicitly identified, already available pip release
supporting report1 and one native OS, can a closed trusted launcher mediate every
source ingress and external effect, with hard aggregate budgets, without replacing
pip's resolver, installing tooling, creating a server/container or broadening S4?

The next gate is to identify a candidate native allocation mechanism for a named
OS and existing report1-eligible interpreter/pip pair, and obtain **separate
authorization for offline containment feasibility work** on that configuration.
Run 009-0007 changes only the scratch contract. The 512 MiB cap is on space
occupied at any instant. Reuse after release is allowed and can cause I/O
contention. Do not discover alternate environments or install/upgrade pip by
inference. Fresh architecture review follows the feasibility work.

The smallest useful slice must pair a source gate with transport/effect mediation;
another standalone URL parser or happy-path report converter would not answer P1:

1. Pin exact pip/interpreter/source signatures. Trace startup, requirement creation,
   candidate preparation, metadata iteration, every session/adapter/redirect and
   native file/socket/subprocess path. State the trusted code assumptions and each
   enforceable interception point before running a resolver operation.
2. With controlled local data and no real network, exercise named transitive
   constraints plus foreign/file/VCS/sdist/relative links, explicit-port variants,
   redirected URLs, direct-adapter calls, private/rebinding address results and
   target/config/import canaries. Prove forbidden effects are denied before they
   occur, using instrumentation independent of the proposed guard. Distinguish
   deliberate helper invocation from resolver-reachable paths.
3. Demonstrate the native aggregate resource and filesystem mechanisms. For
   scratch, run the S7 AC11 offline witness through the proposed allocator:
   enforce the small cap across multiple files, refuse excess allocation before
   consumption while an unlinked file is open, and prove reuse after release in
   a separate trial. Account for initial overhead and allocation granularity,
   verify the refusal triggers bounded reaping, discard and cleanup, and use
   allocator accounting. Demonstrate enforcement at 512 MiB for all scratch
   writers, including the supervisor, before claiming support. Also exercise
   memory outside Python allocations, descendant attempts, timeout/interrupt,
   report/log overflow and cleanup. Abort the spike if a hard S4 control is
   unavailable. Do not replace prevention with polling.
4. Only after those controls pass, and under an explicit grant for that operation,
   attempt one fully offline synthetic wheel-graph dry run that proposes direct
   selections without installation/build/source effects. The current pass did not
   run such a resolver, install an eligible pip or produce report1.

A successful spike still requires a complete plan for the deferred P4 obligations,
native support/refusal witnesses and independent architecture approval. If the
smallest mechanism requires spec changes, new tooling/runtime dependencies or
unavailable OS privileges, record the exact human decision instead of implementing
around it. This pass selects no weaker policy or additional platform prerequisite.

After approved architecture, task graph and separately authorized implementation,
the later real-input gate uses the motivating metrics checkout: obtain its
project-scoped disclosure acceptance, run the ordinary command and inspect direct
population, preview attribution, M/N and remaining gaps. Historical7/7 and1.17 are
not expected constants. That target and live resolver were not accessed here.

## P6 — Closing boundary

No tasks.md or production code is created. Keep the approved spec/evidence and
historical specification review unchanged. Save raw experiment/source bindings,
the current44-key handoff and concise restart note in durable local handoff
storage. Commit only warranted plan/review/roadmap and the prior observation append
after proportionate documentation/provenance/security checks. Current009-0002 is
left for later reconciliation. Stop tonight at architecture blocked unless the
independent review establishes a different supported disposition within scope.
