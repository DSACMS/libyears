# AGENTS.md

## Project

This repository implements the CHAOSS Libyears metric as a small local CLI.

The tool measures dependency freshness using release dates:

`libyears = (latest_stable_release_date - used_version_release_date) / 365.25 days`

The project intentionally favors simplicity, transparency, reproducibility, and long-term maintainability over broad ecosystem support.

## Instruction navigation

This file owns universal scope and working-tree conduct. Use
[SDD_WORKFLOW.md](SDD_WORKFLOW.md) for authority, lifecycle and recovery;
[AGENT_ROUTING.md](AGENT_ROUTING.md) for delegation, actors and review isolation;
[observations/README.md](observations/README.md) for provenance and local handoffs;
and [the pre-push checklist](maintenance/pre-push-checks.md) for publication checks.
Initiating prompts supply task-specific grants and evidence, not replacements for
these standing rules. Approved ecosystem contracts remain in their existing homes.

## Runtime

- Python 3.11+
- Static scans from a source checkout require only the Python standard library.
- A normal installation includes the two pinned resolver libraries for the
  approved Feature 009 slice. Static scanning does not import them.
- No database
- No server
- No containers
- No GitHub API dependency
- Do not invoke package managers or dependency resolvers unless an approved specification explicitly changes this boundary.

## Commands

Run the full deterministic test suite:

`python -m unittest discover -s tests`

Use verbose test output only when diagnosing failures or when test names are materially useful:

`python -m unittest discover -s tests -v`

Run the CLI:

`python -m libyears PATH`

Example:

`python -m libyears .`

JSON output:

`python -m libyears . --json`

## Engineering Rules

- Third-party runtime dependencies are limited to the approved Feature 009 pins.
- Do not change metric semantics without explicit instruction.
- Do not guess missing dependency versions or release dates.
- Prefer returning "unmeasurable" with a reason over fabricating data.
- Network access must be isolated behind registry adapter interfaces.
- Unit tests must not require network access.
- Use `unittest` and `unittest.mock`.
- Add tests with behavioral changes rather than deferring tests to the end.
- Keep modules small and focused.
- Do not refactor unrelated code.
- Do not add package ecosystems unless explicitly authorized by an approved specification or direct instruction.
- Do not implement generic package-manager, plugin, resolver, or semantic-version frameworks speculatively.
- Do not parse semantic versions generically when authoritative registry metadata can answer the question.
- Keep human-readable output separate from JSON serialization.
- JSON output is a versioned, stable machine-readable interface once released.
- Preserve existing ecosystem behavior when adding another ecosystem unless an approved specification explicitly changes it.
- Fail closed when evidence is missing, malformed, ambiguous, unsupported, or unsafe to interpret.

## Human Readability

Optimize implementation for human comprehension and long-term maintenance.

Assume the next maintainer may be an early-career Python developer who did
not participate in the original implementation.

Prefer:

- straightforward, idiomatic Python over clever or compressed code;
- explicit control flow over dense expressions;
- descriptive names over abbreviations;
- small functions with one clear responsibility;
- standard-library patterns familiar to ordinary Python developers;
- data structures that make domain concepts visible;
- comments that explain non-obvious reasons or constraints rather than
  restating the code;
- tests that demonstrate behavior clearly enough to serve as examples.

Avoid:

- unnecessary abstraction;
- metaprogramming when ordinary Python is sufficient;
- clever one-liners;
- deeply nested control flow;
- premature generic frameworks;
- indirection that does not remove meaningful duplication or isolate a real
  boundary;
- abstractions introduced only because a future feature might need them.

When two implementations are similarly correct, prefer the one that requires
less context to understand.

A small amount of duplication is preferable to a premature abstraction when
the duplicated concepts may evolve independently.

Do not reduce correctness, security, or explicit error handling merely to make
code shorter.

During review, treat unnecessary cognitive complexity as a maintainability
defect, not merely a style preference.

## Spec-Driven Development

Substantial features should follow the repository's spec-driven development workflow.

Feature artifacts live under:

`specs/NNN-feature-name/`

The normal progression is:

1. `spec.md` — user-visible behavior, scope, requirements, and acceptance criteria.
2. Clarification/review — resolve product ambiguity before technical planning.
3. `plan.md` — technical architecture for the approved specification.
4. Architecture review — resolve design issues before task decomposition.
5. `tasks.md` — dependency-ordered, bounded implementation tasks.
6. Task-graph review — verify ordering, scope, traceability, and safe task boundaries.
7. Implementation — execute approved tasks.
8. Verification and dogfooding.
9. Read-only convergence review against spec, plan, implementation, tests, and documentation.

When approved feature `spec.md`, `plan.md`, and `tasks.md` exist:

- Treat them as the source of truth for implementation.
- Do not rediscover or redesign approved requirements during implementation.
- Execute only dependency-ready approved tasks.
- Do not modify an approved spec or plan to justify an implementation choice.
- Stop and report a gap rather than inventing a missing product or architecture decision.
- Do not silently expand feature scope.
- Keep acceptance-criteria traceability intact when tasks change.

If implementation reveals a genuine product requirement that the approved specification does not address, return to the specification phase rather than deciding it in code.

## Git / Scope Discipline

Inspect starting staged, unstaged and untracked state. Preserve pre-existing and
unrelated changes, including staged work; do not revert, overwrite, delete or stash
them, or include them in a task commit, merely to obtain a clean tree. If authorized
and unrelated edits overlap, isolate authorized hunks; stop only when safe
separation cannot be established. A preserved dirty baseline is a correct final
state when the authorized work is complete.

Stage explicit files or deliberately selected hunks. Do not use blanket
`git add .`, `git add -A` or `git commit -a`. Inspect the staged diff and whitespace
before committing, then verify final commit scope against the starting baseline.
Commit only within granted authority and keep boundaries coherent and inspectable.

For implementation tasks:

1. Inspect only files relevant to the task.
2. Make the smallest change that satisfies the approved behavior.
3. Run the narrowest relevant tests first.
4. Run broader regression tests at meaningful integration or phase boundaries.
5. Inspect the diff and run `git diff --check` before committing.
6. Keep each completed SDD task independently reviewable.
7. Summarize only:
   - task or phase status
   - files changed
   - behavior implemented
   - tests/results
   - local commit, when applicable
   - unresolved blockers or deviations

Do not make opportunistic cleanup changes.

### Git safety

- One completed SDD task should normally correspond to one local commit.
- Local task commits are allowed when explicitly requested by the execution prompt.
- Do not push unless explicitly instructed.
- Do not tag releases unless explicitly instructed.
- Do not rebase, reset, squash, amend published history, change remotes, force-push, or otherwise rewrite history unless explicitly instructed.
- Never combine unrelated tasks merely to reduce commit count.
- Do not mark a task complete unless its acceptance criteria and required verification pass.

## Commit Messages and Changelog Conventions

Write Git commit messages using Conventional Commits.

Format:

`type(scope): concise description`

Supported types:

- `feat` — new functionality
- `fix` — bug fixes
- `docs` — documentation changes
- `test` — test additions or corrections
- `refactor` — internal restructuring without behavior changes
- `perf` — performance improvements
- `build` — build or dependency tooling
- `ci` — continuous integration changes
- `chore` — repository maintenance

Guidelines:

- Use lowercase types and scopes.
- Write concise, descriptive subjects in the imperative mood.
- Explain the motivation and important consequences in the commit body when useful.
- Reference the SDD feature and task ID when applicable.
- Include `BREAKING CHANGE:` in the commit footer for breaking public contracts.
- Do not claim tests passed unless they actually ran.
- Do not rewrite existing commits merely to enforce this convention.

Example:

```text
feat(npm): support package-lock v3

Extract exact versions for direct production dependencies
without installing packages or executing npm.

Exclude transitive-only dependencies from measurement.

SDD: 002-npm-support/T004
Tests: 101 passed
```

### Changelog Policy

Maintain `CHANGELOG.md` according to Keep a Changelog 1.1.0.

Use these categories when applicable:

- Added
- Changed
- Deprecated
- Removed
- Fixed
- Security

Keep an `Unreleased` section for notable changes not yet released.

Changelog entries must:

- describe meaningful changes from the user's perspective;
- distinguish new functionality from fixes and breaking changes;
- use clear, concise language;
- avoid internal implementation details unless relevant to users;
- avoid duplicating raw Git commit history;
- remain accurate and human-reviewable.

Do not automatically add every commit to `CHANGELOG.md`.

When implementing an approved SDD feature, identify user-visible changes
that warrant changelog entries.

Update the changelog at an approved release or documentation checkpoint,
rather than generating noisy entries after every implementation task.

Do not create releases, move version tags, or publish changelogs without
explicit authorization.

### SuperChangelog Compatibility

Write commit messages and changelog entries so they remain meaningful when
aggregated across repositories and organizations.

Prefer descriptions that communicate:

- what capability changed;
- why the change matters;
- whether behavior or compatibility changed;
- which feature or task introduced the change.

Do not invent impact, adoption, security improvements, or organizational
outcomes that have not been verified.

Keep machine-readable commit conventions separate from human-curated
release notes.

## Filesystem Boundaries

Treat the repository workspace as the default filesystem boundary.

- Do not search, enumerate, inspect, or read files outside the current
  repository unless the user explicitly authorizes a specific external path
  or directory for the current task.
- The existence of readable sibling repositories or home-directory files does
  not imply permission to inspect them.
- When external input is required, ask the user to identify or authorize the
  path rather than searching the filesystem broadly.
- An explicitly authorized external repository may be read only for the
  stated task.
- Do not modify an external repository unless the user separately and
  explicitly authorizes modification.
- Do not inspect unrelated files in the user's home directory, credentials,
  configuration directories, keychains, SSH directories, browser data, or
  other sensitive locations.
- Prefer the narrowest filesystem access sufficient to complete the task.

## Sensitive evidence

Keep credentials, certificate contents/identities, actual private trust paths,
sensitive environment values and private-target details out of tracked artifacts,
commit messages and ordinary diagnostics. Repository-associated local handoff
storage is not permission to retain secrets. Do not reproduce scanner-triggering
material in a fix rationale. Security exceptions remain narrowly scoped and
separately authorized; follow [the security/publication gate](maintenance/pre-push-checks.md).

## Testing and Context Efficiency

Optimize for correctness with low-context execution.

### Focused testing

During implementation:

- Prefer the narrowest relevant test target.
- Prefer compact successful output.
- Do not use `-v` by default.
- Use verbose output when diagnosing a failure, when individual test names are needed, or when a task explicitly requires it.
- Do not repeatedly run the complete suite after trivial changes unless required by the task.
- Run the complete deterministic suite at meaningful integration and phase boundaries.
- If shared behavior is changed, run the relevant regression tests even if the current feature tests pass.

Successful full-suite command:

`python -m unittest discover -s tests`

### Offline determinism

- Deterministic automated tests must not require network access.
- Registry responses should be represented with local fixtures or mocks.
- Live registry smoke tests, when specified, must be separate from deterministic unit correctness.
- A transient network failure in an optional live smoke test must not be misrepresented as a deterministic unit-test failure.

### Context discipline

- Read the smallest relevant source and test ranges needed for the current task.
- Do not repeatedly reread large unrelated files.
- Reuse conclusions already established by approved specs, plans, tasks, and the current thread.
- Do not generate broad repository summaries unless requested.
- Avoid dumping large successful test logs into the conversation when a compact result is sufficient.
- When a command succeeds, report the result concisely rather than reproducing routine output.

## Communication and Autonomy

Do not narrate routine work.

Routine work includes:

- file inspection
- straightforward edits
- normal test execution
- Git status/diff checks
- local commits already authorized by the execution prompt

During autonomous execution, interrupt only when necessary for:

- an unresolved product decision
- an architecture decision absent from the approved plan
- contradictory requirements
- a security or policy question
- a public contract/schema change not already approved
- an out-of-scope requirement
- a blocker that cannot safely be resolved within the current task

Do not ask for confirmation merely to continue behavior already approved by the spec, plan, tasks, and execution prompt.

Completion reports should be concise and contain only the information requested by the execution prompt.

## Phase-Level Autonomous Execution

When explicitly instructed to execute an approved SDD phase autonomously:

- Execute only tasks in that phase.
- Respect task dependencies.
- Complete tasks sequentially unless parallel execution is explicitly authorized.
- Run each task's focused verification.
- Mark a task complete only after its acceptance criteria pass.
- Create one local commit per completed task when authorized.
- Continue to the next dependency-ready task in the same phase.
- Run the full deterministic suite at the phase boundary.
- Run `git diff --check`.
- Confirm authorized work is committed and any unrelated starting changes are
  preserved after the final authorized commit; report that final tree state.
- Stop before beginning the next phase.
- Do not push.

Stop autonomous execution rather than inventing a decision if:

- the approved spec and plan disagree
- required behavior is unspecified
- a new architecture decision is necessary
- existing released behavior would need to change unexpectedly
- a security boundary would need to change
- an acceptance criterion is contradictory or impossible
- completing the task would require explicitly out-of-scope work

## Metric Policy

Default scope:

- Direct dependencies only.
- Exact resolved versions are preferred.
- Prerelease versions are not considered "latest stable."
- No grace period.
- One libyear equals 365.25 days.
- Negative libyear values are clamped to zero only when timestamp ordering anomalies occur and must be flagged.
- A dependency whose used version is the latest stable version must produce exactly `0.0` libyears.
- Dependencies that cannot be measured are excluded from numerical aggregates but included in coverage statistics when their dependency scope was successfully discovered.
- When dependency discovery itself fails and the denominator is unknowable, do not fabricate coverage.

Output aggregates may include repository-wide and ecosystem-specific values as defined by the active schema/specification:

- dependency count discovered
- dependency count measured
- coverage
- cumulative libyears
- mean libyears
- median libyears
- maximum libyears

Individual measurable dependencies should include:

- ecosystem
- package name
- used version
- used version release timestamp
- latest stable version
- latest stable release timestamp
- libyears
- version evidence/source where defined by the active schema

Unmeasurable dependencies should include:

- ecosystem
- package name
- declared version/specifier where available
- stable machine-readable reason

Source-level failures should remain distinct from dependency-level unmeasurable results when the active specification defines that distinction.

## Ecosystem Scope

The current implementation supports direct Python packages from PyPI and
direct npm production dependencies under Feature 002, Yarn Classic evidence under
Feature 003, direct RubyGems lock snapshots under Feature 004, and bounded NuGet project
snapshots under Feature 006 and its repository-source correction. Public JSON output uses
schema version 4, with attributed Python fresh resolution previews, ecosystem-keyed evidence and repository plus
per-ecosystem summaries. Keep source-discovery failures in `source_errors` and
dependency-level failures in `unmeasurable`.

Additional ecosystems may be added only through explicit instruction or an approved feature specification.

Feature 002 authorizes npm ecosystem support according to:

- `specs/002-npm-support/spec.md`
- `specs/002-npm-support/plan.md`
- `specs/002-npm-support/tasks.md`

npm scope is limited to root `package.json` `dependencies`, excluding names
also present in `optionalDependencies`; `package-lock.json` versions 2 and 3
provide exact version evidence. Do not expand npm scope to development,
peer, workspace, or transitive dependencies without a separately approved
specification.

Feature 004 authorizes bounded root `Gemfile.lock` discovery according to
`specs/004-rubygems-support/spec.md`, `plan.md`, and `tasks.md`.
RubyGems scope is all recorded direct DEPENDENCIES, with groups uninterpreted.
Gemfile is never inspected/evaluated; direct-file scans do not activate Ruby.
Only supported public RubyGems.org source authority permits registry lookup;
private/GIT/PATH/multiple-remotes/explicit pins never use public namesakes.
Selected generic/platform evidence establishes package versions, not runtime
compatibility. Requirements are retained without satisfaction/equivalence checks.
Unknown lock fields/sections reject the source; new Bundler formats are not
implicitly authorized. Publication dates describe earliest admissible supported
observable evidence, not complete history; disappearing records may change
measurements. Ruby JSON provenance is additive in schema v3. Never execute
Ruby/Bundler, install/resolve gems, fetch archives/private content, or inspect
credentials. Gemfile interpretation/group reconstruction remains out of scope.

Feature 006 authorizes the base NuGet contract according to its approved `spec.md`, `plan.md`
and `tasks.md` under `specs/006-nuget-selected-evidence/`. Exact directory-only
`--nuget-project NAME.csproj` activation selects one immediate SDK C# project;
root packages.lock.json schema 1 alone supplies selection. Explicit
`--nuget-provenance NAME.json` accepts supplied producer assertions with exact
byte/context binding and supported baseline. All supported explicit direct
PackageReferences count, including test/tool/analyzer/PrivateAssets. Explicit
selection never expands through project/solution traversal; Python --resolved supplies no NuGet
authority. Request/lock minimum coherence is bounded normalization, not resolution.
The prospective correction under maintenance/measurement-evidence-cascade/
supersedes mandatory historical event/content gates. Explicitly accepted v1
producer-origin or v2 bound snapshot/namespace testimony establishes applicable
public namespace before supervised lookup. Exact project/lock/context/completeness/
request association remains essential. Local/public hashes and event testimony
enrich separately reported assurance; unknown/private/conflicting namespace never
uses public namesakes. V1 event meanings remain historical/current stronger facts;
v2 claims no acquisition event. Identity-bound catalog created dates remain required. Complete SemVer-2 registration chooses
greatest listed stable without compatibility filtering. Keep safe evidence staged;
no mismatch selection claim or raw hash/origin/baseline/path/diagnostic disclosure.
Unavailable lock/witness preserves known N with null measurement/coverage/numerics;
unsupported population clears N. Required filesystem primitives fail closed even
where the worker lifecycle is supported. Never execute dotnet/NuGet/MSBuild/target
code, restore/install/resolve, fetch archives, inspect caches/config/credentials,
or use assets/export/CPM/multi-framework/RID/private-feed/portfolio fallback.
Only the installed trusted isolated Python metadata worker is permitted. Live
yield/hash-domain fitness remains unverified; no policy workaround is authorized.

The approved correction under `maintenance/nuget-repository-sources/` governs
ordinary directory NuGet measurement and supersedes explicit-only activation and
006-0020's human-only recognition. Automatically attempt all regular .csproj
candidates in the existing depth0–4/256-directory/10,000-entry/100-project bound,
with existing exclusions and no ancestor links/reparse traversal. Each project
owns independently supported direct external occurrences; never deduplicate
across projects, use solution population or merge through ProjectReference edges.
Occurrence identity combines root-relative project path with case-insensitive package ID;
unknown source population makes repository N/coverage unknown. Known unavailable
whole evidence retains N and null measurement/coverage; individual failures allow
M/N only after whole-source acceptance. Successful sibling rows survive.
Repeatable --nuget-witness PROJECT=NAME.json explicitly accepts testimony per
ordinary source; no discovered witness is implicitly trusted. Existing explicit
--nuget-project/--nuget-provenance remains a single-source precision interface.
Schema3 ordinary output adds nuget_sources and source_id to NuGet rows/errors,
without converting the explicit singleton or changing its output. One supervised
metadata batch retains scan-wide budgets. The prospective evidence cascade governs H3 measurement admission; parser/privacy/
metric and no-target-execution boundaries remain binding. See approved correction spec/plan/tasks and
reviews for exact mapping/output/failure semantics. Original Feature006/006-0020
artifacts remain historical evidence.

The approved correction under `maintenance/nuget-snapshot-population/` adds an
explicitly accepted bound resolved-snapshot population fallback B only when static
A reports unsupported well-framed project evidence. A remains first with unchanged
v1/v2 baseline authority; v3 cannot force B on supported A. V3 separately asserts
exact project/lock byte/name/framework association, coherent snapshot and complete
explicit external Direct snapshot scope. It does not prove current evaluated
project completeness, acquisition/content, deployment or reproducibility. No A
completeness prerequisite for B. Whole schema1 sole-context lock, every Direct's
safe request/selected identity and known literal conflict/duplicate refusal remain
required before B population. Malformed/unsafe/over-budget/DTD project evidence
cannot be salvaged. No parser grammar expansion/evaluation. V3 optional packages
reuse explicitly accepted v2 namespace semantics; empty grants no lookup. No
automatic snapshot or namespace acceptance, public namesake/private fallback or
new repository-file trust route. Source/row population_basis and fixed source
limitations extend schema3; occurrence weighting, arithmetic, unknown/unavailable
coverage, worker safety and historical authority remain unchanged.


Do not infer authorization for Maven, Go, Cargo, additional npm dependency scopes, or other registries from the existence of npm support.

For ecosystem behavior, the approved feature specification takes precedence over generic assumptions in this file.

The approved correction under `maintenance/nuget-repository-snapshot/` adds automatic
B1 population policy to ordinary NuGet sources after unsupported well-framed A and
before explicitly accepted v3 B2. Require unambiguous immediate project/lock
attribution, safe exact current bytes, whole schema1/sole framework and supported
Direct evidence, strict unconditional literal PackageReference/framework extraction,
FULL bidirectional IDs and normalized-request equality, and no known conflict.
Unknown relevant facts can leave B1 unavailable for B2; known ordinary contradictions
cannot be repaired by testimony. A and explicit single-project precision behavior
remain unchanged. B1 does not require A completeness, Git, clean/tracked files or
historical supplier association. Unknown ancillary syntax stays uninterpreted;
no A grammar expansion or evaluation. A coherent copied/dirty/non-Git current pair
may qualify without proving history/evaluated state/acquisition/content/deployment/
reproducibility. qualified_repository_snapshot basis/limitations disclose policy
selection separately from explicit v3 supplier assertions and namespace/assurance.
B1 with no accepted namespace yields known population and per-row
unsupported_dependency_source, zero capabilities/lookups. Existing valid explicit
v3 retains supplier scope/association/namespace, invalid testimony is not ignored.
NO namespace automation, public-namesake or private/unknown fallback is authorized.

The approved correction under maintenance/nuget-conventional-comparator/ governs
ordinary version-age comparator admission. Qualified population/selection can use
nuget.org by disclosed product convention after bounded repository inspection.
The subsequent approved maintenance/nuget-positive-comparator/ correction permits
unassigned alternate acquisition eligibility alone, while positive private/conflicting
assignment, explicit public exclusion, unknown mapping and unsupported relevant
semantics still refuse before lookup. Correspondence is assumed, not
proven; no acquisition/content/producer/evaluated claim. Undisclosed same-ID/version private fork/namesake comparison and public identity
disclosure are accepted limitations; no acquisition/content/history claim follows.
Private/conflicting/unknown policy never reaches HTTP. Exact accepted testimony and closed unique public mapping retain stronger
authority; no public-namesake permission. Ordinary no-witness A can use strictly
qualified current-pair age admission while retaining declaration_derived, missing
stronger baseline limitations and existing witness/precision semantics. Schema3
additive comparator basis is separate from population/selection/assurance. No
outside config, target execution, private endpoint, metric or sibling change.
