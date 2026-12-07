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
