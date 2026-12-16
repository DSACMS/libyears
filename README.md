# Libyears

Libyears measures how far dependency versions lag behind the latest stable
releases in supported direct-source and separate local SBOM populations, using each ecosystem's disclosed time basis. Use it to understand dependency
freshness alongside measurement coverage; age alone does not indicate security risk.

## Quick start

Static scans require Python 3.11+ and can run directly from a trusted
[Libyears checkout](https://github.com/DSACMS/libyears). From its root, use
`python3 -m libyears /path/to/repository`. When the resolver libraries are
absent, the CLI reports its static findings using only the standard library.

### Fresh resolution preview from a checkout

On macOS arm64 with CPython 3.11, set up a virtual environment in the
Libyears checkout and install the two resolver libraries. For example,
to scan a local copy of DSACMS/metrics, run these commands from the
Libyears checkout root.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python3 -m pip install 'packaging==26.0' 'resolvelib==1.2.1'
python3 -m libyears "$HOME/code/dsacms/metrics"
```

If your active virtual environment already contains these pins, run just the
last command. Python loads Libyears directly from the checkout. Replace the
metrics path with the repository you want to scan.

When all direct Python declarations are eligible and lack exact versions,
Libyears automatically tries one metadata-only resolution after the static scan.
Eligible direct and transitive names may be sent to public PyPI by default.
A private name can match a public namesake. Only direct selections contribute ages.
Use `--no-python-resolution` for a static scan, or `--resolved FILE` for your
own version evidence. [How to read the preview](ECOSYSTEMS.md#fresh-resolution-preview)

### Regular installation

To run Libyears from outside the checkout, install it once from the
trusted Libyears source. This also installs both resolver libraries.

```bash
python3 -m pip install .
```

Use the same Python to run `python3 -m libyears /path/to/repository`. The
same preview is available in a CPython 3.11 macOS arm64 virtual environment.
Scans read dependency files and request public registry metadata over verified
HTTPS. They never install dependencies or run the target project's tooling.

For the existing single-view ecosystems, a summary looks like this illustrative
example (not a live scan):

```text
Measured: 2 / 3 dependencies
Coverage: 66.7%
Total:    4.12 libyears
Mean:     2.06
Median:   2.06
Maximum:  2.24
```

Ordinary output shows ecosystems with positive local evidence and keeps relevant
partial/unavailable results visible. Use `--verbose` for discovery, evidence and
limitations, or `--json` for the full machine-readable report. An undisplayed
ecosystem is not certified absent. The report lists measured dependencies and
explains why others could not be measured. A repository without supported evidence
may return no measurement;
that is useful information, rather than a zero-age result.

## What libyears measures

For each measurable dependency, libyears compares the two admitted ecosystem
timestamps. Python/npm/RubyGems/NuGet retain their registry-date policies. Maven
uses versioned public POM modification times as a conventional release-age
surrogate, independently for each available version view:

```text
libyears = max(comparison timestamp - version timestamp, 0) / 365.25 days
```

Total is the sum of measured ages; mean is their average, median their middle
value, and maximum the largest. A dependency at the latest stable version has
exactly 0.0 libyears. Negative timestamp anomalies are clamped to zero and flagged.

Coverage is measured dependencies divided by discovered dependencies. Read it
alongside the total: 0 measured out of 7 and 7 out of 7 describe different results.
Unknown or unavailable coverage is reported as such, rather than as 0%. Unmeasurable
dependencies are excluded from numerical aggregates. [Evidence and coverage details](ECOSYSTEMS.md#common-measurement-model)
explain declarations, exact versions and source failures.

## Supported ecosystems

| Ecosystem | Direct scope and version evidence | Guide |
| --- | --- | --- |
| Python / PyPI | Root requirements.txt or direct file, with exact pins, a supplied snapshot, or a labeled fresh resolution preview | [Python](ECOSYSTEMS.md#python--pypi) |
| npm / Yarn Classic | Root package.json production dependencies excluding optional names; package-lock v2/v3 or Yarn Classic v1 | [npm and Yarn](ECOSYSTEMS.md#npm-and-yarn-classic) |
| RubyGems | Root Gemfile.lock direct dependencies; optional static Gemfile group selection | [RubyGems](ECOSYSTEMS.md#rubygems) |
| NuGet | Automatically attempted bounded .csproj sources with associated packages.lock.json evidence; precision interface also available | [NuGet](ECOSYSTEMS.md#nuget) |
| Maven | Bounded directory POMs; supported static Declared requests, independent Observed view initially unavailable; conventional POM modification dates | [Maven](ECOSYSTEMS.md#maven) |

Directory scans compose supported sources. Maven has its own paired views; its
legacy scalar projection is unavailable. Existing sibling rows and partial
aggregates survive, while legacy repository counts/coverage become unknown.
NuGet counts each project's direct
external dependency occurrences independently, including test/tool/analyzer
references; repeated packages across projects count repeatedly. Discovery is
bounded to depth 0–4 and can leave population unknown. See the guide for exact
[discovery bounds and exclusions](ECOSYSTEMS.md#ordinary-discovery-and-witness-mappings).

## Maven directory scans

Use the same ordinary directory commands, with no Java-specific flags:

```bash
python3 -m libyears PATH
python3 -m libyears PATH --json
python3 -m libyears PATH --verbose
```

Maven output keeps independent **Declared** and **Observed** summaries and discloses
its conventional POM modification-time basis. Declared covers supported static
requests; Observed remains unavailable without an accepted retained-selection reader.
Partial totals cover measured occurrences only. `--resolved` supplies Python only.
See [Maven scope, evidence and limitations](ECOSYSTEMS.md#maven); this capability is
unreleased. Explicitly accepted, byte-bound external parent/BOM evidence can fill
restricted missing Declared scopes using `--maven-management FILE`; see the
[intake format and limits](maintenance/maven-external-intake/README.md). No models
are acquired automatically, and scope evidence grants no public lookup permission.

The [published Maven/SBOM results and retrospective](specs/007-maven-dependency-age/retrospective.md#published-mavensbom-chapter--007-0057)
show the latest retained representative and separate inventory numbers, their
population limits, hosted evidence and explicit remaining-work disposition.

## Local SBOM age

An ordinary directory scan also discovers one existing local CycloneDX JSON 1.5
SBOM. Select a file explicitly when discovery finds multiple candidates, or disable
this source:

```bash
python3 -m libyears PATH
python3 -m libyears PATH --sbom release/bom.json
python3 -m libyears PATH --no-sbom
```

The **SBOM age** section describes that document's unique component-version
inventory, including direct, transitive and unknown relationships. It has its own
measured/unmeasurable tables, total, mean, median, maximum and population age
coverage. Supported exact Maven identities use conventional Central POM
Last-Modified dates. Admitted lookups disclose public package coordinates; public
correspondence is assumed, and relevant private/conflicting/unknown policy refuses
lookup. Missing metadata leaves visible unmeasurable rows and preserves successful
rows and independent source results.

For a larger admitted inventory, `--sbom-budget extended` explicitly permits up to
600 metadata requests and 600 batch seconds, instead of the default 300/300.
The 64 MiB, per-request and per-coordinate limits remain unchanged; partial
results and every unmeasurable member remain visible. This affects SBOM only.

An SBOM is a supplier assertion: it does not establish a current-checkout inventory,
installed/runtime state or complete repository technical debt. Its totals remain
separate from Maven Declared/Observed and legacy direct-source totals. See the
[SBOM guide](ECOSYSTEMS.md#local-sbom-age) for discovery limits, supported identities,
JSON, offline behavior and date limitations. This capability is unreleased.

## Common usage

Use the installed Python or run from the Libyears checkout root. `PATH` is
the target repository directory or a Python requirements file for a direct-file scan.

```bash
python3 -m libyears PATH --json
python3 -m libyears PATH --verbose
python3 -m libyears PATH --resolved resolved.txt
python3 -m libyears PATH --ruby-group default --ruby-group test
python3 -m libyears --help
```

- `--json` emits schema version 4 for automation. [Example and field guidance](ECOSYSTEMS.md#json-output).
- `--verbose` expands discovery, evidence, limitations and diagnostics without changing JSON.
- `--resolved` supplies exact Python versions while repository declarations still
  define direct scope. [Snapshot workflow](ECOSYSTEMS.md#resolved-snapshot-workflow).
- `--ruby-group` selects the union of explicitly named declared groups within a
  conservative static subset. [Group examples and restrictions](ECOSYSTEMS.md#select-declared-ruby-groups).
- `--ca-bundle /path/to/approved-ca-bundle.pem` supplies explicit approved HTTPS trust.
  Keep user-managed bundles outside Git in a durable private location if they must
  survive restarts; temporary directories are unsuitable. Supply the path explicitly.
  [Ecosystem trust rules differ](ECOSYSTEMS.md#tls-and-enterprise-environments).
- For NuGet supplier testimony or precision/debugging, see [witness mappings](ECOSYSTEMS.md#ordinary-discovery-and-witness-mappings)
  and the [explicit single-project interface](ECOSYSTEMS.md#explicit-nuget-project-snapshots).

## Important limitations

- Repository-source populations cover direct dependencies; the separate SBOM
  inventory can include transitive members. The Python preview resolves from
  wheel metadata and labels its hypothetical selections.
  A declaration or range may not establish an exact version. Missing versions or
  dates remain unmeasurable; libyears does not guess them.
- Supported files and syntax are deliberately bounded. Unsupported source evidence
  can make counts/coverage unavailable while successful sibling results survive.
- Results describe supplied evidence and current observable registry history,
  not installed/deployed state, compatibility, reproducible builds or vulnerability.
  Registry record changes can change later measurements.
- Python/npm do not positively verify the applicable public namespace. Ruby requires
  supported public source authority. Ordinary NuGet may use nuget.org by disclosed
  convention after bounded repository inspection: an undisclosed private fork may
  receive the wrong public history, and queries disclose package identities.
  Known private/conflicting assignment or unknown relevant policy blocks NuGet lookup.
  [Source and comparator distinctions](ECOSYSTEMS.md#ordinary-nuget-version-age-comparator).
  Maven also assumes conventional Central correspondence after bounded local policy
  checks. Unassigned alternate/file repositories alone do not veto it; queries
  disclose coordinates and an undisclosed private fork may get the wrong public
  comparison. [Maven comparator and date authority](ECOSYSTEMS.md#maven-comparator-and-time-basis).
- Safe file-access primitives are required for bounded Ruby group/NuGet inputs.
  Maven also requires safe discovery and isolated-worker capabilities; unavailable
  primitives can leave Maven presence/population unknown even in a directory with
  no confirmed POM. Unsupported hosts fail closed; Windows worker lifecycle support does not imply
  usable filesystem-reader support. [NuGet availability](ECOSYSTEMS.md#availability-and-safe-input).
- No ecosystems beyond those listed above are supported. See the [ecosystem guide](ECOSYSTEMS.md)
  for the detailed supported formats, refusal cases and evidence limits.

## Documentation Index

- [Ecosystem Guide](ECOSYSTEMS.md): evidence, detailed examples, output, TLS and limitations.
- [Specification](SPEC.md): normative metric/output contract and approved ecosystem extensions.
- [Changelog](CHANGELOG.md): notable changes; [Roadmap](ROADMAP.md): evidence-backed opportunities.
- [SDD workflow](SDD_WORKFLOW.md), [engineering rules](AGENTS.md), [agent routing](AGENT_ROUTING.md)
  and [observation protocol](observations/README.md): contributor/agent operations.
- [Methodology retrospective](specs/006-nuget-selected-evidence/methodology-retrospective.md)
  and [handoff](specs/006-nuget-selected-evidence/methodology-handoff.md): historical lessons and next-work boundaries.

## About the Project

Libyears is a small local Python CLI with a standard-library static scan. It
measures direct Python, npm, RubyGems, bounded NuGet and Maven evidence, plus a
separate local SBOM inventory, without
requiring a repository host, database or server.

Project website: https://dsacms.github.io/libyears

### Project Mission

Measure the age of direct dependencies using release timestamps from their
public registries through a small local CLI.

### Project Vision

Keep dependency freshness measurement simple, transparent, reproducible, and
maintainable, with human-readable evidence rather than guessed versions or dates.

### Agency Mission

CMS is working to modernize the nation's digital health ecosystem, including
through public infrastructure, improved data sharing and interoperability, and
collaboration that empowers people and improves care. See the
[CMS Health Technology Ecosystem overview](https://www.cms.gov/initiatives/health-technology-ecosystem/overview).

### Team Mission

The function of the CMS Open Source Program Office is to:

> Establish and maintain guidance, policies, practices, and talent pipelines
> that advance access, build trust, and amplify impact across CMS, HHS, and
> Federal Open Source Ecosystems by working and sharing openly.

### Core Team

See [Project Members](COMMUNITY.md#project-members) for contacts and roles.

## Development

### Local Development

[Getting Started](CONTRIBUTING.md#getting-started) covers setup and offline tests.
No compilation or third-party test dependencies are required.

### Coding Style and Linters

See [Coding Style and Linters](CONTRIBUTING.md#coding-style-and-linters) for
engineering guidance and configured checks.

## Contributing

External contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for
issues, pull requests, review, testing and AI assistance disclosure.

## Codeowners

Repository ownership is recorded in [.github/CODEOWNERS](.github/CODEOWNERS).

## Community

See [COMMUNITY.md](COMMUNITY.md) for community principles and roles.

### Community Guidelines

Read the [Community Guidelines](COMMUNITY.md#community-guidelines) and
[Code of Conduct](CODE_OF_CONDUCT.md) before participating.

### Governance

Current roles are in [COMMUNITY.md](COMMUNITY.md#roles--responsibilities);
review, workflow and deferred release policies are in [CONTRIBUTING.md](CONTRIBUTING.md).
There is no separate GOVERNANCE.md policy.

## Policies

### Open Source Policy

We adhere to the [CMS Open Source Policy](https://github.com/CMSGov/cms-open-source-policy).
For policy questions, contact [CMS OSPO](mailto:opensource@cms.hhs.gov).

### Security and Responsible Disclosure Policy

Read [SECURITY.md](SECURITY.md) before reporting vulnerabilities. It links the
reporting programs, scope instructions and unresolved project response expectations.
Do not disclose vulnerabilities or private data in public issues.

### Software Bill of Materials (SBOM)

An SBOM records software components and their supply chain relationships. See the
[repository dependency graph](https://github.com/DSACMS/libyears/network/dependencies),
the project's existing SBOM reference, and [CISA SBOM resources](https://www.cisa.gov/sbom).
The [Executive Order 14028 reference](https://www.gsa.gov/technology/it-contract-vehicles-and-purchasing-programs/information-technology-category/it-security/executive-order-14028)
provides context. The [outbound checklist](checklist.md) and [outstanding actions](outbound-tasks.md)
record project-health review and remaining external gates.

## Public Domain

This project is in the public domain within the United States, and copyright and
related rights worldwide are waived through the [CC0 1.0 Universal dedication](https://creativecommons.org/publicdomain/zero/1.0/)
in [LICENSE](LICENSE). Contributions are released under CC0; submitting an issue
or pull request agrees to that waiver, as described in [CONTRIBUTING.md](CONTRIBUTING.md#public-domain).
