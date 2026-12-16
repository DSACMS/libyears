# Changelog

Notable changes to Libyears are documented here.

## [Unreleased]

## [0.2.1] - 2026-12-16

### Added

- Run the automatic Python fresh resolution preview directly from a trusted
  Libyears checkout when the active CPython 3.11 macOS arm64 virtual
  environment contains `packaging==26.0` and `resolvelib==1.2.1`.
  Run `python3 -m libyears PATH` from the checkout root. The same preview
  attribution is available as in a wheel installation. The checkout still
  supports standard-library-only static scans.

## [0.2.0] - 2026-12-16

### Fixed

- Keep every retained unmeasurable Maven Declared occurrence individually visible
  in ordinary output, with module-qualified identity, labeled version/request
  evidence and its specific refusal reason; retain unknown population and coverage.

- Align ordinary Maven Declared measurements in a module-qualified table with
  accepted latest versions and three-decimal ages, retaining repeated occurrences,
  nondefault artifact identities, paired Observed rendering and full verbose evidence.

- Align human-readable dependency tables using the displayed headers and values,
  including long package names and versions, with right-aligned libyears values.

### Security

- Prevent pathological backtracking when classifying npm registry versions,
  preserving the accepted SemVer forms and release-selection behavior.

### Changed

- JSON consumers should accept **schema 4** for every scan. Python rows measured
  from a fresh selection use `version_source: "fresh_resolution_preview"`.
  Read `version_evidence.pypi.fresh_resolution_preview` for the outcome and
  runtime. The Python and repository summaries set
  `contains_fresh_resolution_preview: true` when their totals include these ages.
  Schema 4 retains the ecosystem fields introduced in schema 3.

- Keep ordinary directory reports focused on positively relevant ecosystems, with
  concise Maven/NuGet limitations and full discovery/evidence detail in verbose
  output. Prefer ecosystem summaries when the repository
  scalar is incomplete; retain discovery/absence qualifications in verbose and docs.
- Document durable private storage for explicitly supplied approved CA bundles,
  without automatic certificate discovery or new trust defaults.

- Ordinary NuGet scans can date qualified selected versions against a disclosed
  conventional nuget.org reference unless supported repository evidence establishes
  a contrary comparator or unsupported package-specific policy. Unassigned alternate
  acquisition sources alone do not block comparison. Disclose possible private
  namesake/fork misattribution and public identity disclosure; preserve stronger
  testimony/mapping and refuse private/conflicting/unknown assignments. Public
  namesake existence never authorizes lookup. Supported
  declaration populations can use the same narrow current-pair measurement floor
  without inventing supplier baseline assertions. Schema v3 adds comparator basis
  and limitations; explicit precision behavior and metric arithmetic are unchanged.

- Measure accepted NuGet project/lock snapshots with explicit package-specific
  public namespace authority, without requiring historical acquisition or content
  agreement for version age. Retain stronger v1 assurance; accept later v2 bound
  snapshot testimony and expose evidence/limitations additively in schema v3.
  Unknown/private namespaces and unsupported populations still fail closed.
  Default human output is concise; verbose/JSON retains assurance detail.

- Ordinary directory scans automatically attempt bounded NuGet project sources.
  Direct package occurrences count independently per project; successful siblings
  survive failures and unknown populations keep repository coverage null. Add
  source-qualified schema-v3 evidence and human project summaries; retain explicit
  single-project selection; the prospective evidence cascade separates measurement
  prerequisites from optional event/content assurance.

### Added

- A regular installation in a CPython 3.11 macOS arm64 virtual environment
  automatically tries one **Fresh resolution preview** when static scanning
  measures zero Python rows and every direct declaration is an eligible
  unpinned name or simple numeric minimum. The preview measures hypothetical
  wheel selections for that Python and platform. Installed, locked or deployed
  versions require separate evidence. Public PyPI may receive direct and
  transitive names, but only direct declarations count toward coverage and age.
  An exact pin, an explicit `--resolved FILE`, or `--no-python-resolution`
  keeps the Python source on its static path. A failed preview preserves static
  findings. A source checkout still supports standard-library-only scanning.
- On the public metrics checkout, static Python coverage was 0/7. The cold
  installed preview measured 7/7 in 36.45 seconds on CPython 3.11.0, macOS
  26.7.4 arm64. Pandas 2.3.3 versus 3.1.2 accounted for all 1.17 libyears.
  Repository-wide coverage remained unknown because NuGet discovery was
  incomplete and the Maven scalar projection was unavailable. [Live acceptance](specs/009-python-fresh-resolution/evidence.md#run-009-0033--cold-installed-live-acceptance)

- Add an explicit extended SBOM metadata budget for larger local inventories,
  preserving finite execution limits, successful partial results and visible refusals.

- Measure a separate local CycloneDX JSON 1.5 SBOM inventory using supported exact
  Maven versions and conventional Central POM modification dates. Directory scans
  discover one document; `--sbom` selects one and `--no-sbom` disables the source.
  Keep direct/transitive labels, visible unmeasurable members and independent age
  coverage/totals without implying current-checkout or complete repository scope.


- Accept explicitly supplied, byte-bound Maven parent/BOM documents through
  `--maven-management FILE` to establish restricted missing Declared scope facts
  and genuinely absent ordinary Declared versions, with inspectable managed origin
  preserved when age metadata is unavailable.
  Disclose the conditional static basis and preserve existing versions, unknown
  coverage, independent Observed and public-comparison policy. No automatic
  model acquisition or build-tool execution is introduced.

- Automatically report independent Maven Declared / Observed dependency-age views
  for bounded directory POMs. Measure supported static requests using explicitly
  conventional versioned-POM Last-Modified dates; keep Observed unavailable without
  an accepted reader, preserve module occurrence weights and honest partial coverage,
  and retain sibling results through an additive schema3 subtree with unavailable
  Maven legacy scalar projection. No Maven/Gradle/Java or resolver runs. Public DPC
  validation confirmed useful partial request reporting with no measured ages under
  bounded discovery and source-policy limits (Feature007).

- Automatically select qualified current NuGet repository project/lock snapshots
  when declaration-first population is unsupported. Require bidirectional literal
  dependency/request/context coherence, disclose the policy basis in schema v3,
  and report missing namespace authority truthfully. No Git or supplier snapshot
  witness is needed for B1 population; explicit v3 remains available. This does
  not establish producer history or authorize public lookup.

- Accept an explicitly bound resolved NuGet snapshot as a population fallback when
  static project parsing cannot establish population. New v3 supplier testimony
  binds exact project/lock bytes and explicit external Direct scope; schema-v3
  evidence discloses the snapshot basis and limitations. Namespace authority stays
  separate; lock presence alone supplies no population or namespace authority.

- Accept explicit per-project supplier witnesses with repeatable
  `--nuget-witness PROJECT=NAME.json` during ordinary repository scans.


- Measure explicitly selected NuGet project snapshots with `--nuget-project`
  and an explicitly accepted producer/supplier witness via `--nuget-provenance`.
  Require coherent lock and accepted public namespace evidence; report optional
  local/public content agreement separately and use nuget.org
  first-receipt dates and greatest listed stable versions. Add safe schema-v3
  evidence and availability reporting without executing dotnet, NuGet or MSBuild.
  Unsupported filesystem safety primitives fail closed.

- Measure explicitly selected declared Ruby groups with repeatable
  `--ruby-group GROUP` on directory scans, using a conservative static Gemfile
  subset and independently authorized exact Gemfile.lock evidence. Unsupported
  or ambiguous syntax fails closed; safe declaration provenance stays separate
  from version evidence. Results describe supplied files only, without executing
  Ruby/Bundler or claiming installed, deployed or runtime scope. Ordinary
  all-direct Ruby scans remain unchanged when the option is absent.

- Measure direct RubyGems dependencies from a bounded root `Gemfile.lock` snapshot,
  alongside Python and npm, without executing Ruby or Bundler. Preserve selected
  artifact and observable publication provenance in additive schema-v3 evidence;
  report unsupported or missing evidence with honest coverage.

- Use root Yarn Classic v1 `yarn.lock` evidence to measure direct npm production
  dependencies with exact resolved versions.
- Scan direct npm production dependencies from the root `package.json`, using
  exact versions from root `package-lock.json` v2 or v3 without running npm or
  resolving dependency ranges.
- Scan npm and PyPI dependencies together, with repository-wide and
  per-ecosystem measurement summaries.
- Report source discovery failures separately from dependency-level
  unmeasurable results, including failures in one ecosystem while retaining
  successful measurements from another.
- Use shared verified HTTPS registry transport for PyPI and npm metadata
  requests.

### Changed

- Schema v3 introduced ecosystem identifiers, per-ecosystem summaries,
  ecosystem-keyed version evidence and separate source errors in the migration
  from schema v2. These fields carry forward into schema 4.

## [0.1.1] - 2026-10-07

### Added

- Support resolved version snapshots as exact version evidence for declared
  Python dependencies, without measuring snapshot-only transitive packages.
- Add portable continuous integration for the test suite.

### Changed

- Improve human-readable measurement diagnostics while keeping the JSON
  contract unchanged.

## [0.1.0] - 2026-10-02

### Added

- Introduce a local Python CLI that measures direct Python dependency age from
  exact `requirements.txt` pins and PyPI release timestamps.
- Report individual measurements, aggregate libyears, coverage, and
  dependency-level reasons when measurements cannot be made.
- Provide machine-readable JSON output and human-readable scan diagnostics.
