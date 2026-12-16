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
both acceptance runs. The [0.2.0 release notes](../../CHANGELOG.md#020---2026-12-16)
describe the fallback and the schema 4 consumer changes.

## Development candidate checks in run 009-0034

On CPython 3.11.0, all three real NuGet worker lifecycle tests passed.
The full deterministic suite ran 1,309 tests in each environment. The
standard-library checkout had eight expected skips, including the seven
pinned-tool cases. With the pinned tools installed there was one
filesystem skip. That run changed documentation and the observation ledger. C2 already exercised the unavailable-directory-descriptor
simulation. The live feature evidence above is the accepted operational
check. The cross-platform matrix and hosted single-pin smoke belong to CI.

Tier 2 Repolinter 0.12.0 exited zero on the candidate files with 11
documentation warnings. Its optional Linguist and Licensee detectors were
unavailable. The committed-candidate whitespace and full-history GitLeaks
checks are recorded with the exact HEAD in the 009-0034 handoff.

## Versioned candidate and publication handoff

Run 009-0035 prepared `dsacms-libyears 0.2.0` from approved commit
`cce1d1440fc7fa67d9a3d49b908f2b2cdba78856`. The release wheel is
`dsacms_libyears-0.2.0-py3-none-any.whl`, SHA-256
`a8ba48cea5a52ba0db0c1ad0701db15734ad9d3855f5acb77b40ef92c5175a52`.

A normal offline installation from the verified wheelhouse installed
`packaging==26.0` and `resolvelib==1.2.1` and passed `pip check`.
All 65 installed Libyears modules matched the accepted development wheel
byte for byte. The runtime dependencies and three license files also matched.
The 009-0033 live receipt identifies that development wheel and the public
metrics input revision `13b2cd48f7bce032351cb54cbba20cfe309a8df7`.
This identity carries the historical C2 and cold live results above to 0.2.0.

The proposed destination is a GitHub Release in `DSACMS/libyears`, with
`refs/heads/main` and the annotated `refs/tags/v0.2.0` pointing to the
candidate commit and the verified wheel attached. The public branch was at
`47b211dc8f0d90302be821fb72e5ec2d8e520511` during preparation. Local
tags establish the `v` prefix. The public repository had no tags or GitHub
Releases when checked. The maintainer retains the publication decision.

The 009-0035 local handoff retains the candidate commit, wheel and check
receipts. Before publication, confirm the remote tip and complete fast-forward
range under the [shipping policy](../../CONTRIBUTING.md#shipping-releases),
[outbound checklist](../../checklist.md) and [pre-push checks](../../maintenance/pre-push-checks.md).
Hosted checks follow publication.
