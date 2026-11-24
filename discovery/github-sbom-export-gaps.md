# GitHub SBOM export and repository gaps — 007-0061

**The acquired metrics export establishes a useful hosted inventory, but supplies
no exact version for its seven non-exact Python requirements.** It supplies two
exact npm inventory versions already present in the local lock, outside the current
production-only population. Four other exports remained queued at this research
run's polling ceiling; OASim returned404. Their usefulness remains unknown.

This advances [007-0060's local-only exploration](sbom-plural-view-gaps.md): the
standard hosted workflow now has an actual representative artifact. The earlier
bounded local absence finding remains historical; it never established absence
of a GitHub export. No reader, product policy or implementation is selected.

## Authority, acquisition and limits

**Human Authority:** authorizes six named public GitHub exports, current official
documentation and bounded read-only inspection of the five established checkouts.
**Author/Orchestrator:** verifies identity, acquires bytes, probes them offline and
authors this comparison. **Fresh Independent Reviewer:** separately audits the
frozen evidence and claims in the [review record](github-sbom-export-gaps-review.md).
**Conversational Synthesis:** no new supplied synthesis serves as execution evidence.
Existing governing instructions and completed Maven/SBOM acceptance remain intact.

Actual starting main is clean at `3fe427954b8393c5d942c50ec4003c13742323f3`.
The original0060 handoff, completion, artifact and all4 tracked/78 private bindings
verify before its once-only observation append. Human-supplied571-second runtime,
session/model/effort/version, context/account/reset readings remain attributed;
original runtime qualifications, unknown confounding and missing before-reading
survive. Standing adjacent continuity supports current before211. No runtime
subdivision, derived credit delta or current-run ledger row is recorded.

The [current GitHub REST documentation](https://docs.github.com/en/rest/dependency-graph/sboms?apiVersion=2026-03-10)
supports public unauthenticated asynchronous export: GET generate-report, then the
returned fetch route,202 while processing and302 to the completed download.
The [user guide](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/establish-provenance-and-integrity/export-dependencies-as-sbom)
describes that workflow. The retired synchronous route was not used. Installed
curl8.7.1 supplies verified TLS; GitHub CLI is unavailable. The successful download
needed no authentication, and none was sought. No repository feature, setting,
Action or dependency
submission was changed.

Limits were saved **before acquisition**: one logical export per repository;
at most8 requests,4 fetch polls with2-second waits,3 download hops and180 seconds
per repository;10-second connection/30-second request ceilings;8MiB per response,
64KiB headers;48 requests/64MiB/720 seconds across the run. A limit is a stop,
not a promise that GitHub finishes generating a report within it. In particular,
the short polling window limits this comparison materially.

Each request uses curl `-q` first, with no inherited credential/trust/proxy
environment, netrc request, config loading, auth header, automatic redirects or
retries. The API-provided temporary HTTPS download is validated before following;
the sole download uses GitHub's delegated Azure Blob host. Headers and signed URLs
are discarded, not retained in logs. No URL inside an SBOM is requested. Export
generation here means GitHub's documented graph export, not a target build/tool.

**Actual disposition:**24 requests,20,311 response-body bytes,32.3363807909991 seconds
operational wall time. This is not agent runtime. All requests have curl exit0;
HTTP statuses and processing limits determine individual outcomes. No authentication,
TLS or byte-ceiling failure was observed. There was no retry or second generation.

## Compact comparison

All five local public origins match the established identities and revisions in
[0060](sbom-plural-view-gaps.md#authority-current-inputs-and-historical-results).
No local super-changelog checkout was accessed. Prior ages below are retained0054
results, not measurements at the current boundary.

| Repository / ecosystem | Acquired format and association | Concrete candidate usefulness | Remaining shortfall / current intake |
| --- | --- | --- | --- |
| DSACMS/medicare_monthly_enrollment_dashboard / npm | No document:201 generation, four202 fetches | Unknown; historical supported production scope measured10/10 | **Resource Ceiling + Evidence:** research poll cap, not an empty graph or a product failure. Format/version unknown. |
| DSACMS/metrics / PyPI, npm, Actions | SPDX2.3; subject `com.github.DSACMS/metrics`, root version `main`; hosted repository association established | Seven PyPI names but0 exact versions;2 distinct exact npm component-version purls outside production scope. No new local version fact or direct-source gain | **Evidence:** Python versions and exact-checkout binding missing. **Policy:** SPDX and npm SBOM intake unsupported; Actions outside ecosystem scope. |
| CMSgov/dpc-app / Maven | No document:201 then four202 | Unknown; no facts to compare with historical143 version/36 policy refusals or unavailable Observed | **Resource Ceiling + Evidence:** poll cap; no basis to infer missing/empty inventory or propose a parser remedy. |
| CMSgov/ab2d / Maven | No document:201 then four202 | Unknown; historical configured54 measurements and73 refusals remain separate | **Resource Ceiling + Evidence:** poll cap; no accepted new model/version/Observed fact. |
| HHS/OASim / NuGet | No document: generation404, message `Not Found` | Unknown; historical51/51 accepted project occurrences unaffected | **Evidence/access blocker:** cause of404 is unestablished; no claim of empty inventory, disabled graph, privacy change or absent dependencies. |
| DSACMS/super-changelog / workflow example | No document:201 then four202 | Unknown; the workflow example was attempted, not inspected as an export or local checkout | **Resource Ceiling + Evidence:** same poll cap. Do not infer ecosystem contents or a reader winner. |

For queued targets the report was not downloaded, and a fetch-job identifier was
not retained for continuation. A later acquisition would require a separately
bounded grant; no additional fetch is made after this run's ceiling. The failed
acquisitions do not justify extending limits silently or guessing package counts.

## Metrics: actual encoded facts and local comparison

The original19,503 bytes were acquired2026-11-24T20:15:44.178020+00:00; SHA-256
`c3110b6e03c7bbabe57aae81ddc5fab464a467addebbb9e938394c8969de3b79`.
SPDX2.3/CC0-1.0 metadata records creation at20:15:43Z and GitHub Dependency Graph/
protobom producer labels. The verified-TLS public API route and matching
subject establish the named hosted-repository source. No commit or local input-byte
association is supplied: root version `main` is a branch label, not local revision
`13b2cd48f7bce032351cb54cbba20cfe309a8df7`. Producer labels prove no build execution.

There are37 package records:1 subject,27 Actions records,7 PyPI records and2 npm
records. SPDX IDs are unique. There are36 DEPENDS_ON relationships plus1 DESCRIBES:
35 dependencies point from the subject; one points from dompurify's types package
to trusted-types. These are represented graph relationships, not36 libyears direct
occurrences or proof of complete production/deployment scope.

| Local Python requirement | Exported version / purl | Exact version gained |
| --- | --- | --- |
| requests | missing / `pkg:pypi/requests` | No |
| pygal | missing / `pkg:pypi/pygal` | No |
| pandas | missing / `pkg:pypi/pandas` | No |
| pytest | missing / `pkg:pypi/pytest` | No |
| pylint | missing / `pkg:pypi/pylint` | No |
| metrics-dash-backend-tools | missing / `pkg:pypi/metrics-dash-backend-tools` | No |
| urllib3>=2.6.3 | `>= 2.6.3` / unversioned `pkg:pypi/urllib3` | No; a constraint remains a constraint |

There is no exact-version conflict to resolve: exact versions are absent. Matching
names/constraints support correspondence with the declarations, not local selection.
No declaration was resolved, no snapshot generated and no dependency edge invented.
The requirements comment about indirect urllib3 does not redefine direct-source scope.

The two exact npm candidates are:

- `@types/dompurify@3.0.5`: represented root edge; matches the local lock and the
  root development dependency.
- `@types/trusted-types@2.0.7`: represented dependency of the first; matches the
  local lock, with no root production or development declaration of its own.

These are2 records and2 distinct version-bearing purls, not2 additional production
occurrences. Both exact versions were already available in package-lock.json;
package.json has no production dependencies. Thus the new useful claim is a named
hosted npm inventory projection, not recovery of missing Python versions or a fix
to the existing npm0/0 result. Graph/public inventory completeness, public namespace,
latest eligibility and package dates do not follow from these purls.

The existing offline document acceptor returns `sbom_unsupported_format` for this
SPDX input, as [Feature008](../specs/008-local-sbom-age/spec.md) intends. It currently
supports CycloneDX JSON1.5/Maven, not GitHub SPDX/PyPI/npm/Actions. This is **Policy**,
not a runtime **Defect**. The earlier independent Dependency-Track inventory, Maven
Declared/Observed and legacy direct-source totals are neither added nor substituted.
No registry lookup, age calculation or release-date claim was attempted.

## Smallest next slice and human gate

**Recommend a specification-only slice for explicitly supplied local GitHub SPDX2.3
npm inventory**, anchored in this actual metrics export. The independent claim is
the document's asserted npm component-version population and represented graph
relationships, not project production directness or an exact-checkout/Observed join.
Hosted repository association suffices for that inventory claim; build/deployment
testimony is unnecessary. No GitHub client dependency or automatic acquisition is
needed in the product.

Minimum finite acceptance witness for the proposed contract:

1. Preserve these exact bytes/subject/provenance; identify37 original records and
   disclose the npm-only projection:2 exact members,27 Actions and7 PyPI records
   outside that scope. Do not turn excluded/unversioned records into zero ages.
2. Preserve encoded identifiers, the root/npm/transitive relationships and distinct
   record-versus-member counts. Define aliases/conflicts explicitly; do not borrow
   Maven occurrence or deduplication rules for SPDX by analogy.
3. Keep the seven Python declarations non-exact and existing direct-source output
   unchanged. Branch labels, duplicate IDs, conflicting purl/version fields, unsafe
   or unsupported framing and absent edges require explicit bounded dispositions.
4. For any later age capability, separately approve source/comparator admission and
   use existing ecosystem date semantics. Exact versions alone authorize no public
   lookup and supply no timestamps. This discovery promises no measured yield.

The **human product decision** is whether this separate npm inventory is worth
specifying when its2 versions are already locked, and whether to approve that narrow
SPDX2.3/npm population/output scope. Namespace/comparator policy for a new evidence
route must be decided before age implementation; roadmap15 is not silently settled.
No implementation is selected by the recommendation or roadmap23 update.

Alternatives remain open: a more patient separately authorized export study could
assess the four queued repositories/example; a genuine exact Python input is still
needed if the priority is metrics' seven missing versions. The partial export set
cannot establish Maven/PyPI versus npm as a general winner. Neither alternative
starts here. Stop at human selection and the subsequent SDD gate.

## Integrity and durable evidence

Helper-resolved `D/007-0061/` retains original prior handoff, acquisition limits,
documentation references, exact procedure, sanitized HTTP journal/dispositions,
`exports/metrics.json`, `export-analysis.json`, `metrics-comparison.json`, bounded
target snapshots and selected current-input copies. Signed URLs/headers and
credential/trust material are not retained. API job-route bytes are not reconstructed.

All five before/after revision, nonignored status, index/tracked-name hashes,
bounded entry identities and43 selected-input hashes agree. OASim's observed dirty/
untracked state survives; the others are observed clean. Input copies agree with
0060, so historical gap diagnoses are reused without refreshing ages. Bounds remain
depth4/256 directories/10,000 entries; metrics/DPC hit directory caps. This is
endpoint preservation within those bounds, not an ignored-content/OS-wide guarantee.
No target code or build tools were executed, and no caches, workstation configuration
or trust files were inspected.
