# SBOM evidence for representative repository gaps — 007-0060

**No new checkout-associated version fact or measurable gain is established for
the five representative repositories.** No SBOM candidate was found within the
inspected local bounds. Retained SBOMs do supply exact versions for other subjects:
the existing Maven inventory already works, and real PyPI records support a future
reader witness. Borrowing those versions would not answer the repositories' gaps.
Absence of an available associated witness is not evidence that SBOMs cannot help.

## Authority, current inputs and historical results

The human selects offline exploration under roadmap23, accepts independent inventory
usefulness, and grants read-only access to five named public checkouts. The author/
orchestrator performs inspection and synthesis; the [fresh review](sbom-plural-view-gaps-review.md)
is a separate role. No new conversational synthesis is supplied as independent
evidence. Existing [governance](../AGENTS.md), [workflow](../SDD_WORKFLOW.md),
[routing](../AGENT_ROUTING.md) and [observation policy](../observations/README.md)
remain authoritative; no implementation or evidence-acceptance policy is selected.

Starting libyears main is clean at `8683759eda44ba02bbe3a9c48de9c117ea3620de`.
The [007-0054 smoke](../maintenance/representative-smoke-007-0054.md),
[007-0055 correction](../maintenance/sbom-metadata-budget/live-validation.md) and
[chapter closure](../specs/007-maven-dependency-age/retrospective.md#published-mavensbom-chapter--007-0057)
are completed historical evidence, not fresh scans or unfinished acceptance.
Roadmap13's evidence cascade is implemented; roadmap5's pyproject discovery and
15's Python/npm namespace question remain separate. No defect was established.

All five public origin identities and revisions match the retained smoke context:

| Public repository | Current revision | Tracked paths / inspected filesystem entries | Search qualification |
| --- | --- | --- | --- |
| DSACMS/medicare_monthly_enrollment_dashboard | `33ec6aa165cf356d2b92b9083822578264869cf8` | 116 / 105 | No cap hit |
| DSACMS/metrics | `13b2cd48f7bce032351cb54cbba20cfe309a8df7` | 3523 / 795 | 256-directory cap hit |
| CMSgov/dpc-app | `d1e413caff5a80f590682d9055962f8103a9a527` | 2309 / 1149 | 256-directory cap hit |
| CMSgov/ab2d | `9c785d41da3f7dd72f5be62cfc42ee7b1bf74459` | 1410 / 613 | No cap hit |
| HHS/OASim | `1e937015e1d242fee5597ea0fbdc4cd5c983f101` | 223 / 226 | No cap hit; existing dirty/untracked state preserved |

The filename search combines tracked paths with no-link filesystem traversal at
depth0–4, 256 directories/10,000 entries per root, excluding hidden, vendor and
environment directories. It recognizes conventional BOM, SBOM, CycloneDX and SPDX
names; arbitrary filenames, excluded/deeper paths and unvisited capped subtrees
remain unknown. This is an exploration bound, not a changed product discovery rule.
No tracked SBOM name candidate or inspected filesystem SBOM candidate was found.
The 43 inspected source inputs (2/3/10/8/20 respectively) match their historical
007-0054 digests. That supports reuse of the missing-fact diagnosis, not current ages.
No workstation configuration, trust material, cache, target code or external tool ran.

## Comparison: what fact is missing?

Counts below are retained smoke results, not new measurements. **Evidence** means
an absent/unestablished fact; **Policy** means an unsupported contract/admission
route; **Resource Ceiling** means a demonstrated finite bound. Multiple causes can
coexist. An unsatisfactory answer alone establishes no **Defect**.

| Repository/ecosystem and view | Missing fact and classification | Available SBOM / association | Existing answer and demonstrable yield | Minimum evidence/capability and surviving limit |
| --- | --- | --- | --- | --- |
| Dashboard / npm direct production | No missing exact fact in the supported ten-row scope. Broader development/transitive scope is **Policy**, not failed direct discovery. | No local witness found; retained corpus has no npm inventory. | Historical10/10; no additional supported gain shown. | First obtain an existing subject-associated npm inventory before proposing an independent npm SBOM adapter. Presence would not establish production directness or public namespace. |
| metrics / PyPI direct | Six bare requirements and `urllib3>=2.6.3`: seven missing exact versions (**Evidence**). SPDX/PyPI SBOM intake is **Policy**. Repository N remains unknown. | No metrics SBOM found; CPython and requests SPDX subjects are different repositories. | Historical0/7. Zero established new associated facts; potential gain unknown. | One existing metrics-associated document with at least one exact matching identity is the smallest witness. A separate PyPI inventory reader would need approval; direct enrichment additionally needs accepted same-context association and direct scope. Dates and comparator authority still needed. |
| metrics / npm production | Root dependencies are empty; one development dependency is outside this scope (**Policy**). | No npm witness found. | Historical0/0 is an empty production population, not a zero-age repository. | Do not expand direct scope to obtain a number. Any separate npm inventory needs its own subject/population and reader contract. Yield unknown. |
| DPC / Maven Declared and unavailable Observed | 143 unsupported versions and36 `maven_policy_unknown` rows; e.g. guice has no version, while dd-trace-api1.38.0 already has one. Incomplete discovery keeps N unknown (**Evidence + Policy**). This search also hits a **Resource Ceiling**. | No target SBOM found. Dependency-Track is a different subject. | Historical0/unknown. Exact SBOM versions might inform a separate inventory; none is established here. | Supply a real DPC inventory; current CycloneDX1.5/Maven support may already serve that independent claim. It cannot bypass known comparator vetoes or repair Declared/Observed association and complete population. No reader change is justified yet. |
| AB2D / Maven Declared and unavailable Observed | Configured result leaves39 unsupported versions,32 unsupported model facts,2 unavailable catalogues; e.g. logback-classic `${logback.version}` lacks an exact fact, logback-access-tomcat2.0.7 has a model limitation, ab2d-filters3.2.6 has catalogue failure (**Evidence + Policy**). N unknown. | No target SBOM found; retained management is a different, already supported evidence route. | Historical ordinary0; CA-only40; CA+management54 measured occurrences. No SBOM gain shown. | A target inventory could avoid requiring the full declaration model for its own population. It would not resolve the existing model, manufacture a catalogue/date or establish Maven Observed. Current supported inventory intake needs no new generic abstraction. |
| OASim / NuGet direct project occurrences | No missing age in the accepted51-occurrence snapshot population. Broader evaluated/runtime scope remains unestablished (**Evidence + Policy**). | No NuGet SBOM found in target or retained corpus. | Historical51/51; no evidenced additional gain. | First supply a real inventory demonstrating a distinct useful population before selecting a NuGet SBOM adapter. Preserve project occurrence weighting; component deduplication cannot replace it. |

Metrics' seven entries are requests, pygal, pandas, pytest, pylint,
metrics-dash-backend-tools and urllib3. The requirements comment describing urllib3
as indirect does not alter the current parser's discovered population. No exact
snapshot was generated or accepted. Existing Python `--resolved` is a supported
snapshot route, not automatic SBOM acceptance. The unrelated historical pyproject
case behind roadmap5 is outside these authorized roots and was not reinspected.

Ordinary AB2D's42 catalogue failures versus configured40/54 successes are distinct
historical invocations, not proof here of a specific HTTP/TLS cause. Exact versions
alone cannot cure those failures. DPC/AB2D historical discovery reports
`maven_discovery_unavailable`; its closed reason does not establish a particular
underlying discovery failure. Our directory caps are separately observed limits.
No SBOM supplies missing registry dates, latest-eligibility authority or permission
to compare a known private/conflicting/unknown assignment with a public namesake.

## What the retained SBOM bytes actually establish

All five original artifact digests match the [reviewed corpus](sbom-corpus-feasibility.md#boundary-and-corpus).
Current offline probes call only document acceptance/identity functions; they do
not scan repositories, use metadata, calculate ages or replay old reports.

| Real retained input | Concrete encoded evidence | Current support / finite extension witness |
| --- | --- | --- |
| Dependency-Track4.13.4 CycloneDX1.5 | 200 external Maven members,43 represented direct and157 transitive; one subject alias excluded under the existing rules | Current parser accepts200 identities. Historical extended validation already measures186/200; five eligibility, five catalogue and four date refusals remain. The former88 budget refusals were addressed by0055, not pending work. No association to the five targets. |
| psf/requests GitHub SPDX2.3 | 19 PyPI records;3 version-bearing matching records represent2 distinct purls: pytest-httpbin2.1.0 and sphinx7.2.6. Sphinx is recorded twice. | Current intake refuses SPDX. A future inventory adapter has a real small identity/duplicate witness, not three proven direct occurrences. None supplies an exact version for metrics' seven names. |
| CPython3.13.0 source-release SPDX2.3 | 20 distinct version-bearing PyPI purls agree with version fields; includes requests2.32.3 and urllib3 1.26.18 | A finite20-record independent PyPI reader witness, not20 prospective metrics gains or measured ages. The two overlapping names have no metrics association; urllib3 1.26.18 also falls below metrics' stated minimum. |
| CPython source fragment | One version-bearing PyPI purl among five package records; no standalone creationInfo/dataLicense framing | Negative full-document witness. Do not salvage it by treating filename or a version as a complete document. |
| commons-lang GitHub SPDX2.3 | 17 Maven identity records, only3 version-bearing; repository-level edges mix project/plugin records | Unsupported format, no target association or occurrence join. An SPDX adapter would expose only those facts, not repair DPC/AB2D. |

These are encoded candidate counts, not complete format conformance or registry
admission. PyPI/npm SBOM support is not implemented; an adapter would require
ecosystem-specific identity, alias/conflict, namespace/comparator and date rules.
Roadmap15's namespace limitation cannot silently become a new reader's authority.
No RubyGems, npm or NuGet SBOM witness was present in this finite corpus; no claim
about their general availability follows.

Three claim levels remain distinct:

1. **Independent asserted inventory:** useful subject/component/version facts do
   not require a checkout join; Dependency-Track already demonstrates this.
2. **Checkout-associated inventory:** needs evidence linking the subject to that
   checkout/revision or input context. Neither colocation nor matching package names
   establishes producing-build completeness or deployment.
3. **Enrichment of direct-source/Observed facts:** additionally needs the approved
   direct membership, source occurrence, variant, context and selection authority.
   A document edge or exact version alone does not supply them. Maven Observed has
   no accepted reader under [S5](../specs/007-maven-dependency-age/spec.md#s5--observed-evidence-and-availability).

For example, Dependency-Track's logback-classic1.5.18 cannot fill AB2D's unresolved
property. Its43 release-POM matches also exclude14 test declarations and have no
current-input association; they are not43 missing target versions. Independent
SBOM member alias/deduplication rules and repeated source occurrences stay separate.
No inventory total is added to Maven Declared/Observed or legacy ecosystem totals.

## Recommended smallest next slice

**Evidence first: qualify one already-existing metrics-associated SBOM offline.**
Metrics has a concrete seven-version gap; adding an adapter against another subject
would not establish benefit there. The human must identify/supply the artifact and
authorize its specific access, then decide what association assertion may be accepted
for a separately labeled checkout-associated inventory. No acquisition, generation,
new testimony or implementation is authorized by this recommendation.

Proposed acceptance criteria for that separate slice:

- Bind one bounded original document to its stated subject, format/version and
  supported association evidence. Record whether it describes a revision, supplied
  input bytes, release or an unbound inventory; do not require deployment proof.
- Demonstrate at least one exact, nonconflicting component identity/version among
  the seven missing requirements. Preserve original references and relationship
  uncertainty. Report the count of qualified facts, never hypothetical ages.
- Distinguish inventory-only from associated and direct-enrichment candidates;
  preserve seven original declarations and unknown repository coverage. Missing
  directness blocks enrichment, not an otherwise useful inventory claim.
- If the artifact is unavailable, unsupported, stale/unassociated or contains no
  qualifying fact, report that result and stop before reader implementation.
  No package tools, metadata requests or version inference are needed.

On available evidence, SBOMs concretely supply exact inventory facts for other
subjects; none closes a representative gap. The highest-value next step is this
single metrics evidence witness, not a cross-ecosystem framework or another budget
change. Publication and any later product selection remain human decisions.

## Integrity and retained evidence

Resolve D using the existing handoff helper. `D/007-0060/` retains `explore.py`,
`targets-before.json`, `targets-after.json`, per-target snapshots,43 relevant input
copies, `historical-input-comparison.json`, `historical-gap-probe.json` and
`corpus-probe.json`. Original corpus bytes remain at exact `D/007-0047/` references.
Before/after revisions, full nonignored Git-status hashes, index/tracked-name hashes,
bounded entry identities and selected-input hashes match for every target. This
preserves the observed dirty state; it is not an ignored-content/OS-wide guarantee.
Raw operational evidence remains noncanonical and excludes trust/configuration.
No live scan, network, target execution/modification, product/schema change or new
age calculation occurred. Prior0059 is reconciled once with missing telemetry and
runtime qualifications preserved; current0060 is not appended to its own ledger.
