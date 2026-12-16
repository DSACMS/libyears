# Feature 009 — Evidence and selection

## Recovery boundary

Specification work began at HEAD
`e1234eb70f47d24e28c2eb2d076520a9fe34d01e`. Staged and unstaged tracked diffs
were empty. Only untracked `demo.sh` and `libyears-demo.txt` were present; they
are human work and are preserved outside the task commit. Read governing
AGENTS.md, SDD_WORKFLOW.md, AGENT_ROUTING.md, the relevant ROADMAP entries and
Python contracts in SPEC/ECOSYSTEMS, requirements/snapshot/constraints/scan/CLI
and their tests. No external checkout inspection was needed.

The human names the metrics checkout as the motivating example. Read only
retained Libyears-local records and demo files, not its live filesystem. Do not
retain private absolute target/trust paths in tracked feature artifacts.

## What the evidence establishes

The human reports ordinary Python0/7 measured and a wheel-only pip dry run
converted to an explicit `--resolved` snapshot yielding7/7 and displayed1.17
libyears. Pandas2.3.3 versus3.1.2 accounts for the displayed total; the other six
match their comparators. The human reports no target dependency installation.

Existing untracked demo/capture corroborate the command pattern and displayed
results. They are not authenticated resolver provenance. The script has an
explicit `METRICS_DRY_RUN=1` branch, wheel-only dry-run/ignore-installed/report
options, a converter accepting report0/1, and temporary-directory deletion.
The other branch obtains an explicit freeze from a selected environment.
Neither branch is ordinary Libyears behavior. Do not execute this script to
investigate history or rerun its pip commands during this assignment.

Durable records located with `python3 tools/observation_handoff.py directory`:

| Local retained evidence | Finding and limitation |
| --- | --- |
| `007-0054/metrics-ordinary.json` | Python discovered7, measured0, coverage0; snapshot_source null. Supports the ordinary missing-exact-version observation at that historical boundary. |
| `007-0061/current-inputs/metrics/requirements.txt` | Six bare names and urllib3 numeric minimum; all seven counted by existing direct declaration policy. Its comment does not remove urllib3 from scope. |
| `007-0061/metrics-comparison.json` and retained export | Earlier hosted SBOM exploration supplies no exact Python versions for these declarations; it does not explain pip's later result. |
| Local `demo.sh` / `libyears-demo.txt` | Later explicit dry-run-to-snapshot workflow and displayed7/7/1.17 witness, as above. Files remain untracked human artifacts. |

No original raw pip report, generated snapshot, complete resolver context or
index/configuration trace was recovered in these retained locations. The script
deletes its scratch files, but that does not prove what existed during the run.
Do not search system temporary/configuration/trust directories to fill the gap.
The capture supplies no explanation for pandas selection, and the figures prove
no installed/deployed/history claim or bounded-execution safety. The feasibility
observation is useful, not a conformance test of this prospective specification.
Specific package versions and totals must not become live acceptance constants.

## Regression question

Available repository history supports **new capability / usability gap**, not
regression of a previously supported automatic-resolution path:

- Initial requirement discovery at `660dd4a` extracts exact pins and classifies
  other declarations as unmeasurable. It does not invoke pip.
- `v0.1.0` (`2317083`) scans exact declarations directly. No ordinary resolver
  path is present in that tagged scanner.
- `f93dde0` introduces explicitly supplied resolved-snapshot evidence. Its SPEC
  still prohibits scan-time resolution and freshly resolved graphs as silent
  repository-version evidence.
- `v0.1.1` (`e2a52a9`) and current scanner retain explicit snapshot joins.
  Current `tests/test_cli.py::test_resolved_dogfooding_snapshot_matches_only_direct_dependencies`
  demonstrates seven direct names using **supplied** snapshot versions and
  mocked PyPI. It is deterministic evidence of the explicit workflow, not a
  historical live resolver or automatic fallback.
- Current `test_scan.py`/`test_constraints.py` preserve exact pin conflict refusal,
  missing/conflicting snapshot rows, and deliberately narrow bare/exact/numeric
  minimum compatibility. Unsupported requirements remain unmeasurable.

Inspection covers the relevant retained parser/scanner/snapshot history and both
local release tags. It does not prove the absence of an unretained external script
or unobserved user workflow. Earlier successful numbers can result from exact
pins or explicit snapshots; coverage differences alone do not establish regression.
The human's selection stands independently of this classification.

## Primary pip references checked during specification

Public documentation retrieval only, on2026-12-07; no target names/constraints,
resolver execution, package acquisition or registry-age requests were sent.

- [Installation report](https://pip.pypa.io/en/stable/reference/installation-report/):
  format1 became stable in pip23.0; report is a proposal/result, not a lockfile.
  `is_direct` denotes direct URL input, while `requested` denotes roots. This
  supports accepting format1 only, despite the demo converter's broader0/1 rule.
- [pip install](https://pip.pypa.io/en/stable/cli/pip_install/): dry-run plus
  ignore-installed produces a proposed resolution; host interpreter/platform
  affect compatibility. This is not proof of a constrained transport or safe
  transitive source handling.
- [Configuration](https://pip.pypa.io/en/stable/topics/configuration/)
  and [pip isolation](https://pip.pypa.io/en/stable/cli/pip/): configuration has
  several levels; isolated mode ignores user config/environment, not a complete
  universal sandbox. Null-device PIP_CONFIG_FILE is documented to disable all
  config loading. Planning must verify controls in the exact supported launch,
  not assume flags compose safely across versions.
- [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/):
  excluding source distributions is a supported precaution. Wheel-only is not
  proof that arbitrary URL/path requirements, network destinations, metadata
  resource use or ambient behavior are constrained.

These sources establish pip semantics, not an already implemented enforcement
mechanism in Libyears. This specification deliberately makes prevention and
useful supported yield obligations for the next architecture gate.

## Human selection and limits

The initial grant selects default resolution where admitted. A follow-up human
decision explicitly rejects automatic public namespace assumption without consent:
use project-scoped acceptance for disclosure of direct/transitive names to PyPI;
thereafter attempt automatically; without it preserve static results and explain
enablement; always retain static-only override. S2 implements this decision as a
durable scope-specific receipt rather than a global or checkout-controlled flag.
Receipt mechanics and practical safe pip controls are architecture obligations,
not claims established by the historical demo.

No package manager/resolver, live measurement, target environment, home config,
trust store or credential search was used in this specification run. No changes
to the unrelated demo/capture, runtime, tests, public changelog or prior approved
ecosystem contracts are needed at this stage.

## Run 009-0006 — Scratch budget decision proposal

**Proposed human decision.** Cap the space a preview can occupy on disk at any
instant. Keep 512 MiB as the proposed per-scan ceiling and accept that the
attempt can write more bytes over time by reusing that space. This protects the
caller from a preview accumulating a large temporary footprint and consuming
space needed by other work. It gives up the current ceiling on cumulative
write activity. The approved S4 still governs while this proposal is pending.

### Origin of the current limit

The recorded human selection was a bounded wheel-only preview, automatic for
eligible scans after project-scoped direct and transitive disclosure acceptance,
with static results otherwise and a static-only override. The retained selection
contains no separate choice of 512 MiB or of how to count rewrites. The number
and wording first appear in the frozen 009-0001 v1 specification (SHA-256
`f6c87db4083b88544cd37feabc12f61971a164e962e8d171001a0700cedf2398`):
`| Scratch writes | 512MiB total, including downloads, report and captured logs |`.
The reviewed correction changed only S2 and AC04. The S4 row was committed
verbatim in `58f85df33263f64536a35b7bf67aba21bdd19ce4`. S4 also requires the
limits to bound live consumption and requires refusal if hard enforcement is
unavailable. The retained record gives no measured sizing rationale. See the
[selection above](#human-selection-and-limits) and the
[specification review](reviews.md#frozen-candidate-v2-and-focused-verification--complete--approve).

The architecture review of [E3](plan.md#e3--per-file-size-is-not-aggregate-scratch-enforcement)
in 009-0002 confirmed that a per-file cap permits several files to exceed the
aggregate. That witness also fails a simultaneous-space budget of the same
size. The later [009-0005 review](reviews.md#run-009-0005--dedicated-pip-and-native-scratch-preflight)
applied the cumulative reading of **writes total** to truncation and rewrite.
Two successful writes totaled 6,144 bytes while retaining 3,072. Under a lifetime
budget, freeing space does not restore spent write bytes. The spec does not use
the word “rewrite” or define physical device-write accounting. Counting the
second write follows from the reviewed lifetime reading of S4. Neither run
established an aggregate enforcement mechanism.

### Resource tradeoff

An enforced lifetime write limit bounds aggregate scratch bytes written during
the attempt, including replacements and deleted output. An enforced occupancy
limit bounds space held concurrently, including overlapping downloads and
outputs. It can recycle released space while the preview is active. The
256 MiB HTTP response budget limits input from the network, but local copies,
rewrites, and work during backtracking can add disk activity without more HTTP.
The 120-second lifecycle, up to five additional seconds for forced termination
and cleanup, and 60 aggregate CPU seconds constrain duration and compute. They
do not bound bytes written, I/O contention, or storage wear. Cleanup releases
scratch and deals with leftovers. A directory-size check after writes permits
transient overshoot and may miss storage still held by an open, unlinked file.
[Apple `unlink(2)`](https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man2/unlink.2.html)

Use 512 MiB as the proposed ceiling to carry forward the existing nominal
limit while changing the resource it measures. For scale, a single stored copy
of 256 MiB of responses plus an 8 MiB report and two 1 MiB diagnostic streams
totals 266 MiB before other temporary files, copies, or filesystem overhead.
This arithmetic does not establish sufficient headroom. Once containment is
demonstrated, measure allocated peaks on the authorized offline graph and during
a bounded backtracking case before claiming useful headroom. Whether repeated
local writes require a separate quantitative limit remains a human risk decision.

### Exact proposed S4 replacement

Replace the scratch resource row with:

> | Scratch space occupied | 512 MiB per scan at any instant, across all resolver scratch, including downloads, generated inputs, temporary files, the report and captured logs on disk |

After the table, add:

> Place all on-disk scratch for the attempt, including supervisor output, in one
> private allocation domain with a hard capacity enforced before allocation.
> The limit covers data and filesystem overhead attributable to that domain,
> including space still held by open files after unlink. Reuse is permitted
> once space is released. Refuse before resolution if the domain cannot enforce
> the limit or if any scratch writer can allocate outside it. An allocation
> failure under this limit terminates the attempt and follows the existing
> reaping, cleanup and proposal-discard rules.

### Smallest offline witness and next gate

Use the proposed native allocation mechanism with a small cap and synthetic
files. Account for initial overhead and the allocation unit. In one trial,
fill the domain with two files, keeping each below the cap. Unlink one while
holding it open. An allocation that would exceed the cap must be refused while
the file still occupies space, even though a directory listing hides it. Verify
that the attempt stops and scratch is removed. In a fresh trial, free space by
closing and deleting a file, then write again. The writes should succeed with
aggregate lifetime bytes above the cap and peak occupancy within it. Verify the
enforcing allocator's refusal and allocation accounting apart from any directory
listing. Demonstrate the cap at the proposed production size and verify all
scratch writers share it before claiming support.

The next gate is explicit human approval of the changed risk and ceiling, then
a focused specification revision and review before a separately authorized P5
experiment. Destination and redirect enforcement, source admission, filesystem
and process containment, other resource caps and cleanup remain P5 obligations.
The synthetic wheel graph still requires all P5 controls to pass. This decision
pass ran no resolver, changed no venv, and supplied no new containment evidence.

## Run 009-0008 — macOS scratch-cap candidate

**Candidate for a bounded offline witness: a fixed-size, kernel-backed macOS
RAM disk formatted as HFS Plus.** Local read-only inspection confirmed macOS
26.7.3 on Darwin arm64 and the built-in `hdiutil`, `diskutil`, `newfs_hfs`
and `mount_hfs`. The intended resolver pair is the existing CPython 3.11.0 /
pip 25.3 venv whose report-format eligibility was established in
[009-0005](reviews.md#run-009-0005--dedicated-pip-and-native-scratch-preflight).
This pass used that retained evidence and did not launch the venv.

The installed `hdiutil(1)` documents a RAM device sized in 512-byte sectors
and wired memory for in-kernel RAM attachments. A raw device of 1,048,576
sectors provides at most 536,870,912 bytes (512 MiB) for the entire filesystem,
including headers, catalog, allocation bitmap and file data. There is no
host image file, sparse backing or external journal in the proposal. HFS Plus
tracks data and metadata in its allocation bitmap and moves a last-unlinked,
open file to its private metadata directory. Its blocks remain charged while
the file is open and become reusable when the filesystem reclaims them after
the final reference closes. A full filesystem can return `ENOSPC`, with
possible short writes of the portion that fits. The device geometry and
allocator enforce the ceiling, while filesystem counters only observe it.
[macOS 26.7 hdiutil(1)](https://man.freebsd.org/cgi/man.cgi?apropos=0&manpath=macOS+26.7&query=hdiutil&sektion=1)
· [Apple HFS Plus format](https://developer.apple.com/library/archive/technotes/tn/tn1150.html)
· [unlink(2)](https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man2/unlink.2.html)
· [write(2)](https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man2/write.2.html)

The mount caps only allocations on that device. The proposed launcher must
place working and temporary directories, generated inputs, downloads, reports
and supervisor logs under the same mount and prevent writes through alternate
paths or inherited descriptors by every scratch writer. Path settings are
insufficient for that proof. The device may reserve up to its full size in
wired host memory, with additional driver and filesystem memory overhead.
It avoids a backing disk file but can create host memory pressure. P5 must
verify host feasibility and enforce the separate 1 GiB resolver process-tree
memory limit. Local docs establish the mechanism, while the installed build's
kernel attachment, exact geometry, noninteractive permissions, reclaim timing
and mount cleanup remain unverified.

### Proposed scaled AC11 witness

1. Under a separate grant, create two fresh 32 MiB devices, one per trial,
   sequentially. Request `hdiutil attach -kernel -nomount -plist ram://65536`.
   Verify the returned device is the newly attached RAM device of exactly
   33,554,432 bytes before formatting only that device. Use built-in
   `newfs_hfs` with 4096-byte allocation blocks and no external journal, then
   mount with `nodev,nosuid,noexec,nobrowse` at a private mountpoint. Verify
   mount identity and permissions. The launcher requires access to the device
   and mountpoint for attach, format, mount and detach. Confirm it can do so
   noninteractively on this build. Stop if kernel attach or any required
   permission is unavailable. A separately approved human setup action would
   establish a laboratory prerequisite only. Run the synthetic writer
   unprivileged. The proposal uses OS utilities and standard-library Python.
   [Apple mount(2)](https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man2/mount.2.html)
2. Precreate empty files A, B and C on the mount. Record writable free bytes
   from filesystem accounting after that setup and verify at least 24 MiB is
   available. In both trials, let F be that free space rounded down to an
   allocation block. Write and sync real sequential data of `floor(F/3)`
   bytes rounded down to a block in each of A and B. Keep A's only descriptor
   open and unlink A. Check its data remains readable and its allocated blocks
   are still charged using descriptor and filesystem accounting. The size
   for C in both trials is `floor(F/2)` bytes rounded down to a block. Verify
   it exceeds writable free space while A is open with room to spare after
   reclamation. No sparse seeks, pre-sizing or directory-size polling.
3. In the refusal trial, write C in allocation-block increments with A still
   open. Expect `ENOSPC` before completing C, allowing only an in-cap prefix.
   Treat all-write success, a wrong-device error, or unrelated I/O failure as
   failure to demonstrate the boundary. Verify the supervisor discards a
   synthetic proposal, terminates and reaps the writer, closes its descriptors
   and verifies unmount and detach. The geometry and the allocator's returned
   counts and error establish refusal. Do not use a polled size to stop writes.
4. In the fresh reuse trial, verify the same initial geometry and payload
   lengths. Close A's last reference after unlink, verify returned free space
   through filesystem accounting and complete the same C write and sync.
   Delete the closed C and write it again to bring cumulative successful writes
   above 32 MiB while occupied storage stays within the device. Verify the
   same cleanup. Record usable capacity and overhead at each trial boundary.

**Next gate.** Separately authorize the synthetic two-trial witness, including
creation, formatting, private mounting and teardown of only the disposable RAM
devices and any required OS-level approval. A pass qualifies the allocator
alone at the tested size. Before a wheel graph, demonstrate the same control
at 512 MiB across all scratch writers and complete the remaining P5 source,
destination, filesystem, process, resource and cleanup checks. No device or
mount was created, no witness or resolver ran, and the specification and plan
remain as reviewed. No alternate OS was needed for candidate selection.

## Run 009-0009 — Static-first preview proposal

**Proposed replacement, pending human acceptance.** The approved
[specification](spec.md) still governs. By human direction the RAM-disk
witness is off the queue. The candidate, probe results and
[architecture findings](plan.md#p2--evidence-actually-obtained) remain history.
The motivating scan measured 0 of 7 direct Python declarations. A wheel-only
pip dry run supplied versions that made 7 of 7 measurable through
`--resolved`, with a displayed total of 1.17 libyears and no reported target
dependency installation. These observations establish the use case.

### Proposed behavior

- Scan ordinary declarations statically first. An explicit `--resolved FILE`
  settles the whole Python source's evidence path. Otherwise keep exact pins.
  When a supported declaration still needs a version and the user has enabled
  resolution for that trusted project and declaration file, try one joint
  resolution including the exact pins. Keep the existing narrow named-input
  subset. Decline directives, includes, paths, URLs and unsupported declarations
  before launch. Reuse project-scoped enablement and revocation outside the
  checkout and `--no-python-resolution` as the per-scan override. Static-only
  scans can still make the existing registry metadata requests.
- Use one explicitly provisioned, trusted resolver venv outside the checkout.
  The existing CPython 3.11.0 / pip 25.3 venv is report-format-1 evidence for
  the first candidate. Provisioning or upgrading it is a separate action.
  Launch pip once outside the checkout in a private temporary working directory
  with only generated requirements and a minimal environment. Request
  `--dry-run`, `--ignore-installed`, wheels only, no cache, no prompts and a
  report. Set public PyPI as the sole configured index with normal TLS
  verification and no ambient pip configuration, extra indexes, credentials
  or proxy settings deliberately supplied. The scan asks pip to resolve and
  download wheels or metadata without installing target packages. Give the
  child a 120-second wall timeout. On failure or cancellation, stop and reap
  the child, discard the proposal and clean up owned scratch. If cleanup
  fails, report it without accepting preview evidence.
- Accept only a bounded, complete supported wheel report with valid public
  origins and one consistent selection per admitted root, preserving exact
  pins. Reject direct-URL or unexpected-source evidence, malformed reports
  and changed input. Missing tooling, a failed or timed-out run or a rejected report
  preserves static measurements, declared population and a short reason.
  Label rows and totals that use a preview **Fresh resolution preview** and
  show the resolver Python, platform and pip version. This is what that
  environment would select at scan time. Declarations still define the
  direct count. Transitives inform resolution, and installed/deployed evidence
  and metric arithmetic keep their existing meanings. Reuse the existing
  version-source field. Use a new JSON schema version only for the material
  change that ordinary aggregates can include preview versions. Mark affected
  aggregates and rows, with a small sanitized status/context entry and no
  duplicate totals or raw pip diagnostics.

### Trust and the human decision

Enabling trusts the project maintainers, the disclosure suitability of its
names and constraints, the provisioned Python/pip, and the package metadata
pip consumes. The venv separates Python packages. Pip still executes with the
caller's OS permissions. Temporary paths and wheel-only dry-run flags are
operating settings. Pip's handling of transitive URLs, local paths, redirects
and source metadata can reach other effects, including build hooks. Report
validation happens after those effects. The proposal drops the old preventive
source, no-build/code-execution, filesystem, credential-access and process-tree
guarantees, the hard 512 MiB scratch cap, the hard transfer, request, CPU,
memory and diagnostic-stream caps, and the whole-tree shutdown and cleanup
deadline. Failures still preserve the static result.
[pip 25.3 install](https://github.com/pypa/pip/blob/25.3/docs/html/cli/pip_install.rst)
· [Python venv](https://docs.python.org/3.11/library/venv.html)
· [Prior redirect and source findings](plan.md#e1--redirect-admission-must-occur-below-request)

The existing opt-in covers direct and transitive names and constraints sent to
public PyPI, with public artifact access under S4. An explicit index selects
where pip starts. It cannot guarantee that redirects or transitive metadata
only lead to PyPI before a request is sent. Choose one:

1. **Keep PyPI-only disclosure.** Enable automatic previews only with a
   separately established preventive boundary limiting pip to verified HTTPS
   on the approved public PyPI and artifact destinations. Without that
   boundary, scan statically and keep `--resolved` available.
2. **Authorize the simpler pip subprocess.** Explicitly accept that pip may
   contact other destinations reachable by the caller, including private or
   local ones, and disclose names, constraints or other request data while
   following links or redirects. Require a new, clearly named project-scoped
   opt-in. Existing PyPI-only consent cannot enable it. The configured index
   stays public PyPI and off-policy reports still fail evidence acceptance.

Until the human chooses, the PyPI-only restriction remains in force.

### Minimum verification after approval

Use offline report and subprocess fixtures to check that consent, static-only
and explicit snapshots gate launch; a mixed pin/missing-version report labels
only the preview rows and affected totals while keeping the declared count;
and unavailable pip, timeout, an invalid report and cleanup failure preserve
static results. Test the chosen network promise before activation. With a
separate grant, run one accepted ordinary scan on the motivating project and
compare its direct population, useful measured coverage and evidence labels
with the static scan. The historical 7 of 7 and 1.17 are context for that
comparison.

## Run 009-0010 — Explicit preview selected

The human selected a maintainer-run dry run, offline conversion and explicit
`--resolved` workflow. Ordinary scans stay static with respect to version
resolution. Libyears retains its existing disclosure policy and receives no
broader consent. This supersedes the automatic proposal above. P5 containment
work is closed for this slice. The earlier probes and RAM-disk proposal remain
historical evidence. See the [replacement specification](spec.md).

## Run 009-0011 — Static-first automatic preview selected

The human selected one ordinary invocation with a zero-measured,
missing-version Python fallback. This supersedes the external-only workflow
from 009-0010 and retires its converter shipping slice. Eligible direct and
transitive names may be queried on public PyPI by default. The authorized
resolver hosts remain pypi.org and files.pythonhosted.org. The retained
redirect and local-candidate findings explain why the venv, index setting and
report validation do not suffice. The RAM-disk and general containment work
remain closed. See the [current specification](spec.md) and
[focused next gate](plan.md#current-disposition--static-first-automatic-preview).

## Run 009-0012 — Offline source and destination feasibility

**Still blocked.** The installed CPython 3.11.0 / pip 25.3 launch,
venv prefix, base interpreter, installed pip location and macOS arm64
identity matched the retained setup receipt. Its SHA-256 was
`7da319139daf6e9f53bcb05dd315f112495544e34f4ca76ec2033ccb8e3e8bf8`.
The serializer matched its recorded digest and emitted report format 1.
The run used the existing venv without provisioning or upgrade.

One synthetic harness exercised the actual pinned pip install command and
resolver, with a separate process for each trial. It used a clean
environment, owned temporary storage, the wheel-only dry-run flags, an
in-memory adapter, and an authentication-call stub. Two private interception
points were tested together: a guard on `PipSession.send` for destinations
and a guard on `Factory.make_requirements_from_spec` before direct
reference construction. The prior [E1 and E2 probes](plan.md#e1--redirect-admission-must-occur-below-request)
were helper-level observations. This run joined those boundaries to the
actual command and resolver with synthetic index and wheel responses.

| Trial | Enforcing layer | Observed effect and outcome |
| --- | --- | --- |
| Named root and named transitive | Factory admitted the named requirement and the session guard admitted the two fixture hosts. | The adapter recorded both index and wheel deliveries. The real preparer was entered for each wheel, and pip returned 0 with a format-1 report distinguishing the requested root from the transitive selection. |
| Off-policy redirect | The prepared request re-entered the session guard. | The injected adapter recorded the initial allowed index delivery only. The guard refused the redirected host before adapter delivery. Pip returned 1 with no report. |
| Transitive remote direct reference | The factory guard refused the direct reference before install requirement construction. | The root index and wheel were delivered. The independent constructor and preparer observers recorded no transitive construction or preparation. The adapter received no foreign request. Pip returned 1 with no report. |
| Transitive local direct reference | The same factory guard refused the local source before install requirement construction. | The root index and wheel were delivered. The independent observers recorded no transitive construction or preparation or open event on the owned candidate path. Pip returned 1 with no report. |

The adapter and effect tripwires were separate from the guards. They recorded
no real DNS, connect, fixture candidate open or helper launch in the measured
trials. The initial setup stub returned an object shape incompatible with pip
and stopped before any fixture delivery. The final harness kept pip's auth
object and stubbed its request call. Only the corrected trials support the
table. The harness launched pip with both test guards and did not exercise
prelaunch refusal with a control missing. The local handoff retains the
harness and sanitized event captures.

Two production gaps remain. First, the fixture adapter replaced the real
connector, so success on an allowed hostname supplied no DNS result,
address pinning or TLS evidence. Installed pip's normal vendored urllib3
connection path resolves the hostname itself and attempts addresses from
those results. The tested session guard never verifies or binds the
address used by that connector. Second, the factory hook sees dependency
specifications from metadata, while installed pip constructs candidates
from finder links through a separate path. Those candidates can reach
preparation without this hook. This run exercised only allowed wheels on
that path. A report filter would run after any effect.

**Next gate.** Decide whether to authorize a version-pinned adapter and
candidate-admission design for this exact launcher. It needs a connector
that binds verified TLS to a checked public address and an admission point
that covers both dependency references and finder-created candidates before
preparation. Require a focused offline proof of those paths and observe
that pip is never invoked when either control is unavailable, with one case
per missing control. Otherwise keep the automatic fallback
blocked and preserve static findings as specified. General containment and
the RAM-disk work remain closed.

## Run 009-0013 — Pinned worker design evidence

The dedicated CPython 3.11.0 / pip 25.3 venv, platform, interpreter prefix
and executable, installed pip location, serializer digest and format-1
serialization matched the retained setup receipt
(SHA-256 `7da319139daf6e9f53bcb05dd315f112495544e34f4ca76ec2033ccb8e3e8bf8`).
The venv was used read-only in isolated, no-bytecode mode. The local handoff
retains the witness, its JSON capture and hashes of 18 inspected source files.

Source inspection mapped the install command's session and resolver factory
methods, pip's two source-ingress routes, and the vendored adapter and
connection ordering. It confirmed that candidate construction consults the
wheel cache before preparation, so an admission hook after construction
would be too late for the proposed design. The [design](plan.md#run-009-0013--pinned-worker-design)
disables the cache at the resolver handoff and gates selected finder links
before the common candidate constructor.

A focused offline witness created one vendored pool manager with a local
`ConnectionCls` substitution. A separate manager retained its original
class. The actual installed urllib3 HTTPS `connect` ran with a mock dial and
TLS wrapper. The wrapper observed the original hostname, `pypi.org`, and
`CERT_REQUIRED`. Installed hostname matching accepted a synthetic matching
SAN and rejected a mismatched SAN. The first harness caught the wrong
exception class for the mismatch. The corrected run caught the installed
vendored exception and verified both outcomes. This is observed library
control flow with simulated effects. It exercised no native socket, IP
validation, TLS handshake, certificate chain or HTTP exchange.

The earlier full synthetic resolver trials were not repeated. The production
adapter, checked numeric dial, source gate and missing-control prelaunch
checks remain proposed and unverified. The blocking product decision is
whether to maintain the private interfaces and exact-pin upgrade review.
The specification and two-host policy are unchanged.

## Run 009-0014 — Automatic resolution parked

The human declined the pinned pip 25.3 integration because maintaining private
hooks across pip, Requests and urllib3 costs too much for Feature 009.
The design and offline findings remain historical. The independent review
approved the design record and stopping decision. The synthetic connector and
resolver results established limited call order, with no production
enforcement mechanism established or shipped.

The metrics demo remains evidence that version recovery can improve coverage:
0 of 7 measured from static inputs and 7 of 7 from an externally produced
preview snapshot. Those versions describe the selections in that preview
environment. `--resolved` continues to accept supplied version evidence.
The pinned proof is off the queue, with no converter workflow selected.
See the [DEFER disposition and reopen criteria](plan.md#current-disposition--static-first-automatic-preview).

## Run 009-0015 — uv resolver alternative

**No maintainable path found under the approved policy.** uv simplifies version
selection and rejects unadmitted direct dependency URLs from registry metadata.
Its supported CLI leaves the preventive destination and artifact-source boundary
unestablished. Feature 009 remains **DEFER**. The one-command, static-first
goal and existing `--resolved` fallback remain as specified.

Astral's current release reference resolved to **uv 0.13.13**. The checkout's
PATH had no `uv` executable, so no local version, resolver or fixture run was
available. This disposition is based on official documentation and tagged
source. [Release 0.13.13](https://github.com/astral-sh/uv/releases/tag/0.13.13)

### Shortest supported resolve workflow

- `uv pip compile` can read generated named requirements from stdin and
  resolve transitives without installing into the target. A proposed launch
  would use private scratch, `--no-config`, `--no-sources`, a clean environment,
  and only `--default-index https://pypi.org/simple/`. Exclude project files,
  includes, constraints, overrides, direct references, additional indexes
  and find-links at admission and launch. Configuration flags alone leave
  environment-controlled settings and credential lookup in play. A qualified
  launch would isolate the documented `NETRC` and uv credential locations,
  keep keyring disabled and omit proxy, auth and alternate-source settings.
  [Compile options](https://docs.astral.sh/uv/reference/cli/#uv-pip-compile)
  · [Configuration discovery](https://docs.astral.sh/uv/configuration/files/)
  · [HTTP credentials](https://docs.astral.sh/uv/concepts/authentication/http/)
- Select an existing trusted interpreter with `--python`, record its version
  and the chosen `--python-platform` (including macOS deployment target where
  applicable), and disable Python downloads. Use a platform-specific
  `--only-binary :all:` compile and `--no-cache`. The wheel policy is useful
  for generated named inputs. uv documents cached-wheel reuse and editable
  builds as caveats to the flag, so fresh scratch and excluding editable and
  other non-registry inputs matter. A timeout and cleanup remain Libyears'
  responsibility. [Compile options](https://docs.astral.sh/uv/reference/cli/#uv-pip-compile)
  · [Targeted resolution](https://docs.astral.sh/uv/concepts/resolution/)
- A fresh scratch `--format pylock.toml` result offers PEP 751 package names,
  versions and recorded wheel URLs. It can list multiple artifacts and the
  index field is optional. Admit only supported, unambiguous normalized
  pins with sufficiently attributable public wheel evidence; decline
  missing, conflicting or nonpublic evidence. Direct declarations still
  control which rows count. Plain requirements and index annotations alone
  leave artifact origin unexpressed. Neither format records all contacts or
  establishes which wheel metadata was actually used. The current approved
  pip/report-1 contract would need a separate resolver/output amendment if
  uv later cleared the preventive boundary.
  [uv lockfile output](https://docs.astral.sh/uv/pip/compile/#locking-environments)
  · [PEP 751 file format](https://packaging.python.org/en/latest/specifications/pylock-toml/)

### Decisive boundary

Astral documents refusal of direct URL dependencies introduced by registry
packages when the URL has no allowed input provenance. The tagged resolver
applies dependency-source admission before issuing the selected dependency's
metadata request. An explicitly supplied URL, path, workspace source,
constraint or override changes that scope and must stay excluded. Artifact
URLs carried by an index are a different input. The Simple API supports
links outside an index origin. The tagged registry wheel metadata path
also has a local-file branch for registry candidates. This is source
evidence of a separate path, without an observed file open from PyPI.
[Transitive URL policy](https://docs.astral.sh/uv/pip/compatibility/#transitive-url-dependencies)
· [Tagged resolver](https://github.com/astral-sh/uv/blob/0.13.13/crates/uv-resolver/src/resolver/mod.rs#L3379-L3404)
· [Simple API](https://packaging.python.org/en/latest/specifications/simple-repository-api/#project-detail)
· [Registry wheel metadata](https://github.com/astral-sh/uv/blob/0.13.13/crates/uv-client/src/registry_client.rs#L1003-L1030)

The tagged registry client follows redirects by re-entering middleware. The
redirect handler validates the HTTP URL and strips sensitive cross-origin
headers. It accepts HTTP or HTTPS redirect targets without the required
two-host/default-port restriction. No supported compile option or environment
setting was found that limits every destination before DNS, binds the dial
to a checked public address and preserves verified hostname TLS. TLS trust,
index selection, proxy-index rewriting and post-run artifact checks address
different parts of the workflow. Offline mode disables fresh network access.
[Registry client](https://github.com/astral-sh/uv/blob/0.13.13/crates/uv-client/src/registry_client.rs#L80-L90)
· [Redirect loop](https://github.com/astral-sh/uv/blob/0.13.13/crates/uv-client/src/base_client.rs#L859-L886)
· [Redirect target checks](https://github.com/astral-sh/uv/blob/0.13.13/crates/uv-client/src/base_client.rs#L943-L1025)
· [Index settings](https://docs.astral.sh/uv/configuration/indexes/)
· [Environment settings](https://docs.astral.sh/uv/reference/environment/)

Trusting PyPI's normal artifact hosting alone would leave redirect, public
address and local-artifact admission gaps. The next qualifying evidence is
a maintained, supported mechanism for both preventive controls on the same
launch path, followed by the existing focused offline witnesses if separately
authorized. Until then the contract retains static findings and declines
before launch. Pinned pip, RAM-disk and general containment work remain closed.

## Run 009-0016 — uv trust decision

**DEFER.** The proposed relaxation was presented for explicit approval. No
approval was received before closeout. The approved preventive policy stays
in force and the ordinary scan preserves its static findings. No stock uv
launch or validation is queued. Resume policy review only on explicit
acceptance of both effects below, or reconsider the feature on evidence of
a maintained candidate that prevents both effects under the existing policy.

### Proposed supported launch

Keep one ordinary static-first scan. Try the preview only for an eligible
Python source with zero measurements because exact versions are missing.
Exact pins, explicit `--resolved` inputs and static-only mode take precedence.
Use `uv pip compile` with a separately provisioned, qualified executable
and explicit existing interpreter and platform. Pass only generated named
requirements. Exclude the checkout and target configuration, direct URLs,
paths, VCS, editables, includes, constraints, overrides, alternate indexes
and find-links. Use private scratch, an allowlisted environment, `--no-config`,
`--no-sources`, `--no-python-downloads`, no proxies or TLS exceptions, and
empty credential state including an explicit empty netrc and uv credential
directory. Disable keyring. Configure only `https://pypi.org/simple/` as the
index. `--only-binary :all:` with no shared cache and no editable inputs
avoids source builds on this path. Compile selects versions without installing
packages. Keep one timed attempt and clean up the scratch files.

### What the proposed trust would cover

| Route | Preventive control, remaining effect and evidence after the run |
| --- | --- |
| Index and dependency sources | A fixed index, scrubbed environment and generated input prevent configured alternate sources. uv's documented rule refuses unadmitted direct dependency URLs from registry dependency metadata. Neither control governs the artifact links supplied by the index itself. A PEP 751 lock can establish recorded wheel origins for acceptance, with an optional index field. |
| Artifact links and redirects | Normal certificate and hostname verification applies to HTTPS requests. The supported launch has no pre-contact restriction to the two approved hosts, HTTPS or the default port, and no checked-public-address binding. If an artifact link or redirect leads elsewhere, uv may resolve a different host, dial another port or a private or loopback address, or send an HTTP request. A request can disclose package names and URL data to the contacted endpoint. The lock can surface a nonpublic recorded link but does not record every destination or redirect. |
| Registry wheel metadata | Generated input excludes user-supplied local paths. uv 0.13.13's registry wheel metadata path can open a wheel from an index-supplied `file:` URL with the scan user's filesystem permissions. The documented CLI offers no pre-open guard for this path. A recorded local origin can be refused after compile. Source inspection identified the branch. The tagged request builder uses the wheel file location directly when no proxy-index route is configured. No such file access from PyPI was observed. |

Accepting ordinary PyPI delivery alone leaves both the redirect/address gap
and the possible local wheel metadata read. Taking the supported uv path
would require trusting uv and PyPI-supplied artifact links and delivery to
avoid both unwanted requests and unwanted file reads. That explicitly gives
up Libyears' prevention guarantee for those resolver effects. It would grant
no alternate input sources or credentials. Libyears' own registry requests
would retain their existing disclosure and destination policy.

After a successful compile, require a bounded fresh `pylock.toml` with
unambiguous compatible pins and attributable public wheel origins. Discard
missing, malformed, conflicting or off-policy selections. The lock is
selection evidence and cannot attest to the requests or files used en route.
Use only direct pins in the existing measurement path. Label recovered ages
**Fresh resolution preview** and disclose what uv would select for the
stated interpreter and platform. Keep static findings on failure.

[Prior uv evidence](#run-009-0015--uv-resolver-alternative)
· [Tagged registry request builder](https://github.com/astral-sh/uv/blob/0.13.13/crates/uv-client/src/registry_client/registry_wheel_request.rs)
· [Tagged local wheel metadata read](https://github.com/astral-sh/uv/blob/0.13.13/crates/uv-client/src/registry_client.rs#L1095-L1110)

## Run 009-0017 — Libyears-owned resolver proof

**Offline proof passed. Feature 009 stays DEFER.** A small provider backed
by synthetic Simple API JSON records and wheel Core Metadata sidecars used
the public resolvelib provider interface. Libyears can own candidate and
metadata admission while delegating version selection and backtracking. The
approved spec, planning disposition and roadmap remain in force.

The fixture declared `demo-alpha>=1` and `demo-bridge`. Alpha offered 2.0 and
1.0, bridge 1.0 required helper >=1, and helper 1.0 required alpha <2. The
metadata trace reached alpha 2.0 before alpha 1.0. The final map contained
alpha 1.0, bridge 1.0 and helper 1.0. The baseline measured **0/2**, with
both declarations missing exact versions and zero age lookups. The
**Fresh resolution preview** measured **2/2** and displayed **1.00 libyears**
from mocked dates. In the same process, selected direct pins went through
`parse_snapshot_text` and `scan_repository(snapshot=…, lookup=…)`; there
was no intermediate pin file. The measured rows and date calls were alpha and
bridge only. The prototype supplied the preview label and the existing
measurement path retained its snapshot attribution.

A second named fixture had one registry listing with a `file:` wheel URL.
The provider refused the URL during candidate admission. The synthetic
transport recorded only the listing request and no candidate or metadata
request. The test harness rejected Python socket and subprocess effects.
It demonstrated admission order at the owned provider seam with an in-memory
transport. It exercised neither native DNS, verified TLS, redirects nor a
production metadata reader.

The scratch proof has 85 nonblank, non-comment lines for candidate admission,
metadata binding and resolver wiring, excluding imports, fixture transport,
assertions and demonstration code. The snapshot and metric algorithms were
reused. A maintained version would still own the PyPI listing/sidecar reader
and effect limits, candidate and environment policy, and the scan lifecycle
and attribution. The proof chose descending stable versions with compatible
wheel tags, checked Python requirements and the hash and identity of sidecar
metadata, and refused URL requirements, markers and extras. It assumes one
relevant wheel per version and a hashed sidecar; it does not define production
handling of multiple wheels, optional metadata fields or fuller dependency
semantics. It makes no claim of matching pip's choices.

**Smallest next check, separately authorized.** Read one public PyPI Simple
JSON response for a known public project such as `requests` and at most one
compatible wheel's advertised hashed Core Metadata sidecar. Validate the
scheme, role-specific host and port before DNS, use a checked public address
for the dial with hostname-verified TLS, and refuse redirects for this
first check. Record whether the listing exposes the wheel URL, Python
requirement and sidecar digest in usable form, and whether the matching
sidecar binds the wheel name/version and exposes its `Requires-Dist`
entries. Report missing or unsupported evidence without fetching an archive,
building or installing a package. This is a metadata witness, prior to any
end-to-end resolution or product decision.

### Offline replay

Run against the recorded checkout or any checkout with the same Python
snapshot and scan interfaces. In the retained private scratch directory
run `"$scratch/venv/bin/python" -I -B "$scratch/preview.py" "$PWD"` from the
checkout. The scratch program SHA-256 is
`6c4d10ca60c49e27060d9c9ada04e5320d47add0235fe04e148bafadadc76e1a`.
The local restart note points to the scratch copy; the prototype is outside Git.

The observed environment was CPython 3.11.0 on macOS arm64. The only
setup downloads were the two universal wheels below. Their SHA-256 values
matched the corresponding wheel entries in the official version JSON.
Installation used a scratch venv, a hash-pinned requirements file,
`--no-index --no-deps --require-hashes`, and the local wheel directory.
After that, the proof needed no network.

- `resolvelib==1.2.1`, SHA-256
  `fb06b66c8da04172d9e72a21d7d06186d8919e32ae5ab5cdf5b9d920be805ac2`.
  [Official PyPI metadata](https://pypi.org/pypi/resolvelib/1.2.1/json)
- `packaging==25.0`, SHA-256
  `29572ef2b1f17581046b3a2227d5c611fb25ec70ca1ba8554b24b0e69331a484`.
  [Official PyPI metadata](https://pypi.org/pypi/packaging/25.0/json)

For reconstruction if scratch expires, use the declaration and version
graph above with `py3-none-any` wheels and `Requires-Python: >=3.9`.
Generate simple `files` rows with a SHA-256 under `core-metadata`, then
serve email-format metadata at each synthetic wheel URL plus `.metadata`.
Use January 1, 2020 for alpha 1.0 and January 1, 2021 for alpha 2.0 and
bridge 1.0. Verify the direct selection and date calls above and make the
refused candidate's listing observable separately from its metadata
request. Real sidecar availability remains an open question.
[Simple Repository API](https://packaging.python.org/en/latest/specifications/simple-repository-api/)
· [PEP 658](https://peps.python.org/pep-0658/)

## Run 009-0018 — One public pandas metadata witness

**Validated pandas 2.3.3. Feature 009 stays DEFER.** On the retained CPython
3.11.0, macOS 26.7.3 arm64 environment, the public Simple API listed the
non-yanked wheel `pandas-2.3.3-cp311-cp311-macosx_11_0_arm64.whl`.
The historical metrics preview selected this version for the row that
accounted for its displayed age gap. This check used that version as a
witness. The wheel tag occurs in the retained interpreter's supported tags
(`packaging` 25.0), and the listing's `Requires-Python: >=3.9` admits 3.11.0.

At 2026-12-09T22:44:22Z the scratch reader made these two requests:

| Request | Response | Representation bytes | Read cap |
| --- | --- | ---: | ---: |
| `pypi.org/simple/pandas/` | HTTP 200, Simple JSON media type, API 1.4 | 1,727,064 | 8 MiB |
| Advertised wheel's `.metadata` on `files.pythonhosted.org` | HTTP 200, `application/octet-stream` | 91,215 | 256 KiB |

The listing supplied the wheel URL, Python requirement and Core Metadata
SHA-256
`40ee953dc7ca155840b639a1881ff84578075187fce0ac20eeda55a7fa0d9a90`
before the second request. The sidecar bytes matched that digest. Core
Metadata 2.1 declared `Name: pandas`, `Version: 2.3.3` and
`Requires-Python: >=3.9`. Name and version matched the parsed wheel identity,
so the provider could use the exact candidate `pandas==2.3.3`. Among 85
`Requires-Dist` fields, the base environment activated
`numpy>=1.23.2; python_version == "3.11"`. Using that dependency in a
resolver would require marker handling beyond the offline prototype.

The reader admitted the fixed Simple URL and the selected artifact URL's
derived sidecar by role before DNS. It used a direct numeric socket dial
after checking all returned addresses as public, then verified certificate
and hostname using the admitted hostname for SNI before sending HTTP.
It reused Libyears' verified trust selector and Maven response framing.
The local path refused non-200 status lines, redirects, duplicate or
unsupported body framing and non-identity content encoding. It set a
12-second socket timeout and a 35-second wall timer for the scratch attempt.
It offered no proxy, authentication, retry, alternate artifact or archive route.

Both host lookups returned four acceptable addresses. Both dials used a
checked IPv4 answer, matched the connected peer to that answer and completed
hostname-verified TLS 1.3. The shared selector used the existing pip-bundled
CA fallback. Both responses used Content-Length within their caps. Python
audit events counted two address lookups, two connects and two HTTP sends.
No redirect, timeout or over-limit response occurred on this live path.
Offline checks exercised eligible wheel selection, a digest mismatch,
wrong-role URL refusal before DNS, query-bearing artifact refusal and
loopback rejection. This run used existing tooling and performed no
installation, archive download, additional package lookup, resolution or
metrics-checkout access.

This establishes one usable real metadata path. Metadata availability across
a dependency graph, real-candidate backtracking and preview coverage and ages
remain open. The smallest proposed metrics validation, under a separate
grant, is one isolated declaration using the historical bare `pandas` input.
Compare its static row with a bounded fresh preview in the same interpreter
and platform. Report direct-row coverage, selection attribution and either
the resulting age or the first unresolved evidence gap. Keep transitive names
out of age lookups and the population count. The historical version and total
are observations and do not set the acceptance criteria.

[Public Simple endpoint](https://pypi.org/simple/pandas/)
· [Validated sidecar](https://files.pythonhosted.org/packages/9b/35/74442388c6cf008882d4d4bdfc4109be87e9b8b7ccd097ad1e7f006e2e95/pandas-2.3.3-cp311-cp311-macosx_11_0_arm64.whl.metadata)

## Run 009-0019 — Isolated pandas preview stopped at a transitive sidecar

**Static 0/1 measured. Preview stopped before selection and age comparison.**
The scratch declaration contained only `pandas`, the bare declaration
recorded in the historical metrics preview. The existing static path
reported `non_exact_version` and made no age lookup. The metrics checkout
was outside this run. Feature 009 stays **DEFER**.

The scratch flow reused the 009-0017 provider's identity, preference and
constraint handling with resolvelib 1.2.1 on retained CPython 3.11.0,
macOS 26.7.3 arm64 and packaging 25.0. It used fresh Simple and Core Metadata
responses because 009-0018 retained a summary without the response bytes.
It tried higher stable versions first among compatible non-yanked wheels,
ranking compatible tags within a version. It required a matching sidecar
digest and name/version, evaluated dependency markers for this interpreter
with no extras selected, and refused active URL or extras dependencies.
The historical pandas version was not pinned. A complete graph would feed
only its pandas pin into the existing in-process snapshot and PyPI age path.

The first pandas candidate was **3.1.2**, from
`pandas-3.1.2-cp311-cp311-macosx_11_0_arm64.whl`. Its listing and validated
sidecar admitted Python 3.11. The sidecar required
`numpy>=2.0.2; python_version < "3.14"` and `python-dateutil>=2.9.0` in
this environment. The NumPy 2.4.6 sidecar also validated and declared no active
dependencies here. The Simple response advertised the compatible non-yanked
`python_dateutil-4.0.0-py3-none-any.whl` with `Requires-Python: >=3.11`
and a sidecar SHA-256 of
`39adffb0c736bb6b6839f89fd158bb9b9ad54a3a795e0ea2ea53e79e1f821907`.
The sidecar GET passed TLS and HTTP status/framing admission and then failed
the media-type check. The scratch diagnostic recorded the refusal without the
returned media type. It stopped before the application read, hashed or parsed
the sidecar body. There was no retry, fallback to an older candidate, final
pandas version, accepted preview coverage or pandas age comparison.

| Request | Representation bytes read |
| --- | ---: |
| pandas Simple JSON | 1,727,064 |
| pandas 3.1.2 Core Metadata | 16,693 |
| NumPy Simple JSON | 2,931,229 |
| python-dateutil Simple JSON | 31,042 |
| NumPy 2.4.6 Core Metadata | 6,608 |
| python-dateutil 4.0.0 Core Metadata | Refused at response media type |

The run used **6 of 16** new HTTPS requests. Each destination passed
role-specific URL admission before DNS. The reader checked all returned
addresses, dialed a checked numeric public IPv4 address and matched the peer
before sending HTTP with hostname-verified TLS 1.3. The shared verifier used
its existing pip-bundled CA fallback. Audit events counted six DNS lookups,
six connections and six HTTP sends. The reader enforced 8 MiB for each
Simple or age response, 256 KiB for each sidecar, a 12-second socket timeout
and a 120-second live-attempt ceiling within the 20-minute run timebox.
There were no redirects, retries, full wheels, builds, or installations.
The 009-0017 offline proof still passed. A second offline fixture checked
marker-aware traversal, refusal of out-of-scope dependency and age lookups
and budget refusal before DNS.

**Next gate, separately authorized.** First add an offline refusal witness
that records a sanitized response media type before rejecting it. Then use
the retained listing, wheel URL and advertised digest for at most one
diagnostic GET of the same `python-dateutil` 4.0.0 sidecar. Record the type
under the same verified transport and framing/size rules. If admitted,
verify the digest and Core Metadata identity before considering further graph
work. If refused again, keep the gap and decide how the prototype should
treat unusable candidate metadata before another preview. The full metrics
graph remains outside this gate.

## Run 009-0020 — python-dateutil sidecar media-type diagnostic

**HTTP 200 with `binary/octet-stream`.** The unchanged sidecar allowlist
accepted `application/octet-stream` and `text/plain`. The reader refused
the response at that check before reading, hashing or parsing the body.
The result supports testing a narrow reader correction. This response
provides no evidence about the validity of the body.

The 009-0019 receipt and captured Simple listing verified against their
recorded SHA-256 values. The listing bound the compatible, non-yanked
`python_dateutil-4.0.0-py3-none-any.whl` to the same exact sidecar URL logged
at the refusal, with advertised SHA-256
`39adffb0c736bb6b6839f89fd158bb9b9ad54a3a795e0ea2ea53e79e1f821907`.
No index refresh was needed.

The scratch diagnostic recorded status and a bounded media-type token
without parameters or response body data. Offline fixtures confirmed that
HTTP 200 with an unsupported type and HTTP 302 both recorded a diagnostic
and refused before body access. The fixture stream failed on body reads and
checked that the reader stopped at the end of the headers.

At 2026-12-10T14:50:05Z, one GET on `files.pythonhosted.org` used the retained
artifact URL plus `.metadata`. The destination passed admission before DNS.
The reader checked all four returned addresses, dialed a checked public
IPv4 address and completed hostname-verified TLS 1.3 using the existing
pip-bundled CA fallback. It retained the 12-second socket timeout,
120-second attempt ceiling, bounded header framing and 256 KiB body cap.
The audit observed one lookup, one connection and one HTTP send. There
were no redirects, retries or further package requests.

PEP 658 and the Simple Repository API specify the sidecar location and
advertised digest but prescribe no HTTP media type for that sidecar. The
Simple API media types describe the index representation. The observed
`binary/octet-stream` is therefore a reason to test one explicit addition
to the scratch sidecar allowlist, while keeping the digest and parsed Core
Metadata identity as required acceptance checks. The header alone cannot
establish either. [PEP 658](https://peps.python.org/pep-0658/#specification)
· [Simple Repository API](https://packaging.python.org/en/latest/specifications/simple-repository-api/#serve-distribution-metadata-in-the-simple-repository-api)

**Next gate, separately authorized.** Test the explicit sidecar-only
`binary/octet-stream` admission offline. Confirm that valid bytes can pass
and that wrong digests and wrong names or versions still fail. Then make
at most one GET of this bound sidecar under the same transport and size
limits to check its advertised SHA-256 and parsed name/version. Stop after
the sidecar. Feature 009 stays **DEFER**.

## Run 009-0021 — python-dateutil sidecar digest matched, metadata parsing stopped

**HTTP 200 with `binary/octet-stream`.** The scratch reader admitted the
response media type for the bound wheel sidecar, and all 7,341 bytes matched
the SHA-256 advertised by the retained Simple listing. The Core Metadata
parser then rejected the `Metadata-Version` field. No parsed name or version
was accepted, and no sidecar body was retained for resuming the isolated
pandas preview. Feature 009 stays **DEFER**.

The retained 009-0019 receipt and admitted Simple response bound the GET to
the exact `python_dateutil-4.0.0-py3-none-any.whl.metadata` refused in
009-0020. The listing's SHA-256 was
`c89ca2e6ee5fb152d49a169067c02b9f651abdf57962c3c20edc1bbb2e298b68`.
The advertised and observed sidecar SHA-256 was
`39adffb0c736bb6b6839f89fd158bb9b9ad54a3a795e0ea2ea53e79e1f821907`.
The private receipt binds both digests to the index capture and exact wheel
and sidecar URLs.

The scratch change added exactly one MIME type to the sidecar allowlist when
the candidate matched the validated binding with an advertised SHA-256.
Offline fixtures admitted matching bytes and identity, rejected a wrong
digest, name or version, and still refused this type for the index and an
unbound sidecar. The one live GET at 2026-12-10T15:05:28Z used destination
admission before DNS, a checked public IPv4 peer and hostname-verified TLS
1.3 with the existing pip-bundled CA fallback. It retained the 12-second
socket timeout, 120-second attempt ceiling, and 256 KiB sidecar cap. Audit
counted one lookup, connection and HTTP send. There were no redirects,
retries, index refreshes, or other package requests.

On the retained CPython 3.11.0 and packaging 25.0, strict
`Metadata.from_email` failed with the field-level diagnostic
`Invalid Core Metadata fields (metadata-version)`. The diagnostic
captured the field name without its value or parser subreason. The evidence
therefore cannot distinguish an unsupported metadata format version from
another validation error in that field. The allowlist change resolved HTTP
admission alone.

**Next gate, separately authorized.** Test a bounded diagnostic offline
that distinguishes missing, duplicate, malformed, and unsupported
`Metadata-Version` declarations while preserving strict Core Metadata
acceptance. If one further GET is authorized, verify its digest first and
report only the sanitized version or the refusal classification. This run
ended at the sidecar without resuming the pandas graph.

## Run 009-0022 — Captured python-dateutil sidecar declares Core Metadata 2.5

**One `Metadata-Version: 2.5` declaration. Identity remains unverified.**
The header is well formed and 2.5 is a standardized Core Metadata version.
The pinned packaging 25.0 parser supports versions through 2.4 and
reproduced its strict `metadata-version` refusal on the retained bytes.
The already available pip 25.3 environment also vendors packaging 25.0
with the same metadata-version support. Neither provided a strict 2.5
comparison. No tooling was installed or upgraded. [Core Metadata specification](https://packaging.python.org/en/latest/specifications/core-metadata/#metadata-version)

The retained 009-0019 Simple listing and receipt bound the candidate
`python_dateutil-4.0.0-py3-none-any.whl` to the exact advertised sidecar.
One GET at 2026-12-10T15:38:38Z returned HTTP 200 with
`binary/octet-stream` and 7,341 bytes. The existing bound-sidecar
media-type correction admitted it. The destination passed admission
before DNS, the connection used checked public IPv4 and
hostname-verified TLS 1.3, and the existing 12-second socket timeout,
120-second attempt ceiling and 256 KiB cap applied. There was one
address lookup, TCP connection and HTTP send. No redirects, retries,
index refresh or other package requests occurred.

The body matched advertised SHA-256
`39adffb0c736bb6b6839f89fd158bb9b9ad54a3a795e0ea2ea53e79e1f821907`.
The exact bytes and receipt were saved in the local observation directory
for this run before any metadata parse. The receipt marks the capture
`diagnostic_only` and links the wheel and sidecar URLs to the retained
Simple capture and its SHA-256
`c89ca2e6ee5fb152d49a169067c02b9f651abdf57962c3c20edc1bbb2e298b68`.
Offline fixtures showed that a digest match survives strict parser
refusal, a mismatch creates no evidence, and the bounded header diagnostic
distinguishes missing, duplicate, malformed and unsupported versions.
The offline replay rechecked the binding and digest before inspecting
the header and invoking the existing strict parser. It accepted no
package name, version or dependency fields.

**Next offline step, separately authorized.** Replay the retained bytes
with a trusted strict parser that supports Core Metadata 2.5. Packaging
26.0 introduced the Core Metadata 2.5 import-name support in PEP 794 and
is a concrete candidate. Recheck the digest, normalized name, exact
version, and applicable dependency fields. Keep the captured bytes
diagnostic-only until those checks pass. Feature 009 stays **DEFER** and
the pandas graph remains outside this run. [Packaging 26.0 changelog](https://packaging.pypa.io/en/stable/changelog.html)

## Run 009-0023 — Isolated pandas fresh-resolution preview completed

**Static 0/1 measured. Isolated pandas fresh-resolution preview 1/1
measured, 0.0 libyears.** The bare `pandas` declaration produced
`non_exact_version` statically. On CPython 3.11.0 and macOS 26.7.3 arm64,
the owned provider selected pandas **3.1.2** from the retained compatible,
non-yanked `cp311-cp311-macosx_11_0_arm64` wheel evidence. The existing
Libyears measurement path received only the pandas pin via an in-memory
snapshot. Its PyPI comparator also returned 3.1.2, with the canonical
release timestamp `2026-11-30T17:12:33.275630+00:00` on both sides.
The internal attribution remained `resolved_snapshot`. The experiment
labels this measurement an isolated fresh-resolution preview.

| Selected package | Version | Active requirements |
| --- | --- | --- |
| pandas | 3.1.2 | `numpy>=2.0.2` under Python 3.11 and `python-dateutil>=2.9.0` |
| NumPy | 2.4.6 | None |
| python-dateutil | 4.0.0 | `tzdata` |
| tzdata | 2026.6 | None |

Before the preview, packaging 26.0 strictly validated the retained
7,341-byte python-dateutil Core Metadata 2.5 sidecar offline. Its
advertised SHA-256, normalized name, exact version, Python requirement
and active dependency fields passed. It was eligible for this experiment
without another GET. The original diagnostic capture is preserved.

The run reused five HTTP bodies from 009-0019 and the one sidecar from
009-0022 after verifying the retained receipts, hashes and applicability.
The new preview used **3 of 16** HTTPS requests for the tzdata Simple
listing, the advertised tzdata wheel metadata sidecar and the pandas
age comparison. The sidecars matched their advertised digests, then
passed strict metadata and identity checks. The reader enforced
destination admission, checked public numeric IPv4 dials, verified
hostname TLS 1.3, bounded response reads and recorded one HTTP send
per request. The full selection and age replayed offline with identical
results and zero network effects. Transitive packages contributed no
rows or age requests.

Two separate verified HTTPS requests obtained the packaging 26.0
release metadata and universal wheel. The wheel matched advertised
SHA-256 `b36f1fef9334a5588b4166f8bcd26a14e521f2b55e6b9de3aaa80d3ff7a37529`.
That wheel and the retained hash-verified resolvelib 1.2.1 wheel were
installed into a new scratch venv using only local files and required
hashes. No target dependency wheels were downloaded or installed.
The original prototype, dedicated resolver and Codex environments
were preserved.

This closes only the isolated pandas experiment. It combines retained
listings and sidecars with a live age comparator. The full metrics
environment and the product preview remain unevaluated. Feature 009
stays **DEFER**.

## Run 009-0024 — Public metrics preview stopped at pygal metadata

**Ordinary Python coverage was 0/7. No Fresh resolution preview result.**
The owned resolver exhausted its eligible pygal candidates. All five
digest-matched wheel sidecars for pygal 3.0.5, 3.1.0, 3.1.1, 3.1.2 and
3.1.3 declared Core Metadata 2.1 and included `License-File`, which strict
packaging 26.0 rejects for that metadata version. The five admitted
`metrics-dash-backend-tools` candidates (0.1.0, 0.1.1, 0.1.2, 0.1.3 and
0.1.5) all required `pygal>=3.0.5,<4.0.0`. Candidate refusal and replay
left that constraint unsatisfied. No final direct pins, age requests,
or preview total were produced.

The checkout identified as `DSACMS/metrics` at
`13b2cd48f7bce032351cb54cbba20cfe309a8df7` was clean before and after.
The root requirements, npm manifest and npm lock bytes were identical
across the run. The ordinary invocation ran on that checkout first
with external effects disabled. Its Python rows were requests, pygal,
pandas, pytest, pylint, metrics-dash-backend-tools and `urllib3>=2.6.3`.
The npm sibling reported unknown coverage and 0/0 measured. It had no
registry requests and stayed separate from the Python preview.

The prototype used CPython 3.11.0 on macOS 26.7.3 arm64 with the retained
packaging 26.0 and resolvelib 1.2.1. The scratch candidate filter refused
22 older pylint wheel rows with malformed `Requires-Python` specifiers
and could still evaluate independently eligible wheels. An offline replay
verified that behavior before continuing. The resolver also excluded
individual digest-matched pygal candidates whose complete Core Metadata
failed strict parsing. It reused all successful captures on continuation
and retained the rejected sidecars as diagnostic-only. No fields were
removed or rewritten to obtain acceptance.

Validated backend-tools metadata required `pandas>=2.2.3,<3.0.0` in
every candidate considered. The resolver therefore reached and validated
pandas 2.3.3 as a candidate, matching the historical demo's pandas pin.
The dependency bound explains why this graph considered an older pandas
than the isolated 009-0023 preview. The historical pip report remains
unavailable, so its exact reasoning and displayed total cannot be
reconstructed. No pandas selection was accepted for the current graph.

The run used **22 of 48 HTTPS requests**, 11 Simple listings and 11
sidecars, with no age lookups. New listings supplied the candidate time
basis. The NumPy 2.4.6 sidecar from 009-0019 was reused only after its
wheel URL and digest matched the newly admitted listing. The reader
used pre-contact destination admission, checked public numeric IPv4,
hostname-verified TLS 1.3, bounded reads, 12-second socket timeouts and
the existing per-attempt time limit. The single request journal persisted
across scratch corrections and no URL was requested twice. No redirects,
full wheels, builds, or installations took place. Offline replay
reproduced the same unsatisfied constraint with zero network effects.

**Smallest next decision.** Decide whether to retain strict refusal or
authorize a compatibility policy for the demonstrated legacy
`License-File` mismatch. The captured graph prefix and all five refused
sidecars allow an offline test without refetching. The current evidence
supports no shipped metrics preview slice. The isolated pandas result
remains a single-root feasibility witness and Feature 009 stays **DEFER**.

## Run 009-0025 — Legacy License-File admitted, metrics request budget exhausted

**Ordinary Python remained 0/7. The Fresh resolution preview stopped
before requesting the pluggy 1.7.0 sidecar.** The cumulative journal
reached 48 of 48 HTTPS requests. The current run used all 26 remaining
requests, 14 Simple listings and 12 sidecars. The pluggy listing was
captured and its sidecar request never reached DNS. The graph remained
incomplete. There were no final direct pins, age requests, measured
preview coverage or libyears total.

The scratch provider treated the selected legacy `License-File` version
mismatch as an informational diagnostic. It first checked SHA-256 and
header framing, then attempted strict parsing. When the specific
version mismatch was the only parser failure, the provider validated
the remaining parsed fields strictly without interpreting license
paths or changing the retained bytes. Unknown fields and errors in
framing, format, identity, Python compatibility, or dependencies
continued to refuse. Candidate ordering and wheel admission stayed
under the existing rules.

Offline checks admitted all five previously refused pygal sidecars
with identical body bytes. Ten negative fixtures verified refusals for
bad digest, name, version, dependency specifier or marker, active URL
or extras, unknown field, header framing and unsupported metadata
format. In the resumed traversal the information-level compatibility
summary counted three candidates with the same `License-File` finding:
pygal 3.1.3, dill 0.4.1 and mccabe 0.7.0. The five targeted pygal
checks included four versions the resumed traversal did not need.

The prior journal and response bytes were carried forward intact.
The reader reused existing responses as needed without refetching. The live reader retained the same destination,
TLS, timeout and response-size rules and observed 26 DNS lookups,
26 connections and 26 HTTP sends. Byte and digest checks passed on
all 26 new receipts, and the budget stop replayed offline with zero
external effects. The verified metrics revision and root requirements,
npm manifest and npm lock remained unchanged. The npm sibling stayed
separate at unknown coverage and 0/0 measured. Production code and
Feature 009's **DEFER** disposition were preserved.

The private evidence contains the cumulative request journal, cached
listing and sidecar bodies with receipts, rule fixtures, and replay
output. With separate authorization for additional requests, resume
at the bound pluggy 1.7.0 sidecar, then complete dependency validation
before any direct age lookup. The retained prefix needs no refetch.

## Run 009-0026 — Metrics Fresh resolution preview completed

**Ordinary Python 0/7. Fresh resolution preview 7/7, 1.17 libyears.**
The owned provider completed a 28-package graph, passed only the seven
direct selections in memory to the existing Libyears snapshot path,
and measured the following rows.

| Direct declaration | Preview selection | Latest stable | Libyears |
| --- | --- | --- | ---: |
| requests | 2.34.2 | 2.34.2 | 0.00 |
| pygal | 3.1.3 | 3.1.3 | 0.00 |
| pandas | 2.3.3 | 3.1.2 | 1.17 |
| pytest | 9.2.0 | 9.2.0 | 0.00 |
| pylint | 4.2.0 | 4.2.0 | 0.00 |
| metrics-dash-backend-tools | 0.1.5 | 0.1.5 | 0.00 |
| urllib3>=2.6.3 | 2.8.0 | 2.8.0 | 0.00 |

The validated backend-tools candidate required `pandas>=2.2.3,<3.0.0`.
The existing release-date policy compared the pandas 2.3.3 canonical
upload timestamp `2025-09-29T23:16:53.287821+00:00` with 3.1.2 at
`2026-11-30T17:12:33.275630+00:00`, yielding 1.1683695841194832
libyears before display rounding. All other rows contributed 0.0.
The historical pip demo also displayed 1.17, but used pylint 4.1.5;
its raw report remains unavailable.

The run resumed the verified 48-request prefix and first fetched the
bound pluggy 1.7.0 sidecar. The human removed the total request-count
cutoff across the journal, transport and audit. The reader retained
the no-repeat rule, 12-second socket timeout, bounded representation
sizes, public address and hostname-verified TLS checks, and digest and
metadata identity checks. It made **20 new GETs** (3 Simple listings,
10 sidecars and 7 direct age responses). The metrics experiment journal
now records **68 requests** (28 listings, 33 sidecars and 7 age
responses), all with distinct URLs. The completed traversal used 43
distinct responses already retained before this run: 40 from the
metrics prefix and 3 earlier sidecars bound by matching digests. No
URLs were refetched, no rate-limit responses occurred, and no target
archives or code were used.

The selected `License-File` diagnostic applied to pygal 3.1.3, dill
0.4.1, mccabe 0.7.0, and pytz 2026.6. Pytz's digest-bound sidecar and
index omitted optional `Requires-Python`. The scratch reader kept
matching wheel tags mandatory and validated each supplied Python
constraint. Offline checks accepted the absent optional field with
a compatible tag, and rejected malformed or incompatible declared
constraints and an incompatible tag. The preexisting source,
identity and dependency checks and the narrow metadata rule remained
in force. Offline replay reproduced the entire selection, seven rows
and exact total without DNS, connections or HTTP sends.

The public metrics revision
`13b2cd48f7bce032351cb54cbba20cfe309a8df7` and the root requirements,
npm manifest and npm lock remained unchanged. The ordinary npm
sibling stayed separate at unknown coverage and 0/0 measured. The
preview used CPython 3.11.0 on macOS 26.7.3 arm64, packaging 26.0 and
resolvelib 1.2.1. This is one completed public wheel-only comparison
using retained and newly fetched evidence. Feature 009 stays **DEFER**.

## Run 009-0033 — Cold installed live acceptance

**PASS on the public metrics checkout.** On December 16, 2026 the ordinary
installed CLI automatically measured all seven direct Python declarations
against live public PyPI in **36.45 seconds**. The preceding static control
measured 0/7. The preview total was **1.1683695841194832 libyears** (1.17
rounded). Only pandas contributed positive age.

| Direct Python dependency | Live preview selection | Live latest stable | Libyears |
| --- | --- | --- | ---: |
| requests | 2.34.2 | 2.34.2 | 0.00 |
| pygal | 3.1.3 | 3.1.3 | 0.00 |
| pandas | 2.3.3 | 3.1.2 | 1.17 |
| pytest | 9.2.0 | 9.2.0 | 0.00 |
| pylint | 4.2.0 | 4.2.0 | 0.00 |
| metrics-dash-backend-tools | 0.1.5 | 0.1.5 | 0.00 |
| urllib3 | 2.8.1 | 2.8.1 | 0.00 |

**Candidate and inputs.** A fresh non-editable source install from reviewed
HEAD `bb6a95569f17d11ad0fdc1cc015e82ff1cc0532a` used the three verified
local wheels, build isolation and normal dependency processing. The
independently built wheel matched the C2 SHA-256
`e4841fd491a90aae26d10cc8a81eb1cce19f0a63e2e6857a9d36030e65ef0bef`.
All 65 installed Libyears modules matched the frozen source. The runtime was
CPython 3.11.0, macOS 26.7.4 arm64, packaging 26.0 and resolvelib 1.2.1.
The read-only DSACMS/metrics checkout was clean at
`13b2cd48f7bce032351cb54cbba20cfe309a8df7` before and after both commands.
The root requirements, npm manifest and npm lock matched their Git blobs
at both command boundaries. The requirements SHA-256 was
`224d1bddab44fe8d496ced15e1c9ea629038efa499544cea8dd05f3eebb6abc3`.
Six declarations were bare names and the seventh was `urllib3>=2.6.3`.

**Execution.** From private scratch outside either checkout, the installed
`python -m libyears METRICS --json --no-python-resolution` control took
0.213 seconds. All seven Python rows had reason `non_exact_version`.
The single live command was `python -m libyears METRICS --json`, with a fresh
process and empty private temporary directory. It used the normal trigger,
installed worker, production transport and existing public source, address
and verified TLS checks. An external read-only observer counted worker
directories, parsed the atomically written reply before cleanup and retained
selected fields. It observed one attempt, bound to the requirements digest.
The worker reported **28 Simple listing GETs, 28 wheel-metadata sidecar GETs
and seven direct age GETs**, 63 total. Request counts describe uncached
attempts at the HTTP send boundary. There was no aggregate request limit,
fixture injection or second live rendering. Both commands exited zero with
empty stderr and cleaned their worker scratch.

**Attribution and limits.** The schema 4 Python preview status was
`complete` with the qualified runtime and `public_pypi` policy. All seven
rows carried `fresh_resolution_preview`. The Python and repository summaries
marked their inclusion. The Python denominator and seven measured names
matched the seven declarations exactly. There were no Python row-local or
terminal failures. The worker recorded 22 invalid index Requires-Python
diagnostics and four legacy License-File diagnostics. npm stayed at 0/0.
NuGet discovery was incomplete and the Maven scalar projection was unavailable
in both scans. Repository-wide coverage therefore remained unknown.

**Comparison with C2.** The live and offline Python runtime, coverage, total
and six complete dependency rows matched. The captured urllib3 listing and
age response used in C2 lacked 2.8.1. Live PyPI dated 2.8.1 to
`2026-12-15T06:58:41.065839Z`, after the December 10 fixture capture and before the December 16 C2 replay. Its preview and latest
stable versions both moved from 2.8.0 to 2.8.1, leaving its age at zero.
The evidence supports a registry change. These comparisons describe
hypothetical public selections for this runtime. Deployment and lock history
require separate evidence. The elapsed time is one cold observation.

The private 009-0033 handoff retains the two CLI reports, the observed worker
counts, input and timing records, wheel receipt and offline comparison.
Live JSON SHA-256 was
`3d8ded2136d53f0aa204211e96dbddfa015ed3f9fe11f4d5cf567adaef1fc632`.
The remaining gate is the human release decision. Publication requires
separate authority.

Independent review verified the installed bytes, request counters, seven row
calculations and ledger append against frozen evidence tree
`44a3ed37a24a54566f1e4e14aaee10d29457f33e`. A fresh reviewer verified the
wording corrections on tree `95a525a42ed3e9d9377d3164083992b24170bdd4`
against the observer, before/after receipts and dated urllib3 captures.
Both reviews support live acceptance. All 53 focused scanner, output and
observation-handoff tests passed offline.
