# Feature 009 release validation

**Approved for release on 2026-12-16.** In run 009-0034 the maintainer accepted
the reviewed offline C2 and cold live results for the installed Python preview.
The candidate carries the implementation at
`bb6a95569f17d11ad0fdc1cc015e82ff1cc0532a` and live evidence at
`9e33a482ae12c543434f82b8d7ff4e599de41ddd`. The release-preparation changes
record this decision, the release notes and the prior observation.

## Accepted evidence

| Check | Result |
| --- | --- |
| Installation | A fresh offline source installation reproduced the C2 wheel SHA-256 `e4841fd491a90aae26d10cc8a81eb1cce19f0a63e2e6857a9d36030e65ef0bef`. All 65 installed modules, the project license and the two Maven license/notice files matched the reviewed build. |
| Installed C2 | All 26 retained CLI case outputs were verified. The offline metrics replay measured 7/7 direct Python dependencies from a static 0/7. The standard-library checkout retained its static baseline. [C2 review](reviews.md#run-009-0032--t004-ordinary-cli-and-installed-c2) |
| Cold live acceptance | The production worker and public PyPI transport measured 7/7 direct Python dependencies from static 0/7 in 36.45 seconds on CPython 3.11.0, macOS 26.7.4 arm64, with packaging 26.0 and resolvelib 1.2.1. Pandas 2.3.3 versus 3.1.2 contributed all 1.1683695841194832 libyears. The other six direct comparisons were zero. [Live evidence](evidence.md#run-009-0033--cold-installed-live-acceptance) |

These are hypothetical selections for the qualified runtime. The live scan
reported 28 listing, 28 sidecar and seven age GETs. Python coverage was 100%.
npm contributed zero direct dependencies. Incomplete NuGet discovery and the
unavailable Maven scalar projection left repository-wide coverage unknown.
The accepted artifact and input bindings allow the local candidate to reuse
both acceptance runs. The [Unreleased notes](../../CHANGELOG.md#unreleased)
describe the fallback and the schema 4 consumer changes.

## Local release checks

On CPython 3.11.0, all three real NuGet worker lifecycle tests passed.
The full deterministic suite ran 1,309 tests in each environment. The
standard-library checkout had eight expected skips, including the seven
pinned-tool cases. With the pinned tools installed there was one
filesystem skip. The release changes affect documentation and the
observation ledger. C2 already exercised the unavailable-directory-descriptor
simulation. The live feature evidence above is the accepted operational
check. The cross-platform matrix and hosted single-pin smoke belong to CI.

Tier 2 Repolinter 0.12.0 exited zero on the candidate files with 11
documentation warnings. Its optional Linguist and Licensee detectors were
unavailable. The committed-candidate whitespace and full-history GitLeaks
checks are recorded with the exact HEAD in the run handoff.

## Publication handoff

The local artifact retains its reviewed development version `0.1.2.dev0`.
The release notes stay under `Unreleased` until the maintainer selects the
public version and release channel. The next action belongs to the maintainer:
specify the destination and ref or artifact, then publish the verified candidate
or delegate that exact operation. A public version change produces a new
artifact that needs its own build and identity checks. For a Git push,
verify the destination tip, fast-forward range and exact candidate first,
then verify the published ref and hosted checks. For context, the local
`cms/main` and `github/main` tracking refs both pointed to `47b211d` during
preparation. The evidence HEAD was 39 commits ahead of that snapshot. Any
push approval should cover the complete outgoing range at publication time.

The local check results and final commit ID are retained in the 009-0034
observation handoff. The repository's [shipping policy](../../CONTRIBUTING.md#shipping-releases),
[outbound review](../../checklist.md), [open outbound actions](../../outbound-tasks.md)
and [pre-push checks](../../maintenance/pre-push-checks.md) govern publication.
Candidate-specific hosted CI and public distribution remain pending.
