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
