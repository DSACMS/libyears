# Local checks before authorized publication

Run relevant locally reproducible hosted checks on the committed candidate before
pushing. Record exact commit, tool versions, results and gaps. This checklist does
not authorize a push or security exception, and local success never establishes
actual hosted CI success.

Apply the [publication actor and delegation policy](../SDD_WORKFLOW.md#publication-actors-and-delegation)
before selecting who executes the push. Keep preparation/check evidence, human
authorization, tool permission, execution and subsequent observation distinct.

From the repository root:

```sh
python3 -m unittest tests.test_nuget_worker.RealWorkerTests
python3 -m unittest discover -s tests
git diff --check
python3 tools/check_gitleaks.py
```

The first three correspond to the Python CI job on the local OS/interpreter.
For filesystem-related test changes also discover and run the full suite with
`os.supports_dir_fd` patched to an empty set BEFORE test discovery. This preserves
real-reader skips and exercises portable semantic and refusal witnesses. Do not
report this as Windows execution. The actual OS/Python matrix and worker lifecycle
steps remain required hosted evidence. The separate live PyPI check can be run
with the workflow's exact temporary single-pin procedure when network access is
authorized; distinguish registry/environment failures from offline correctness.

`tools/check_gitleaks.py` is the canonical local history gate. It requires the
observed hosted GitLeaks **8.30.1**, rejects shallow history, uses the actual
`.github/.gitleaks.toml`, runs hosted `detect` mode with fully redacted logs and a
temporary SARIF report, and propagates scanner failure nonzero. It installs
nothing and adds no suppression. Commit intended changes first: history detection
does not scan uncommitted new content. A checkout scan may supplement it.
Run the committed-history gate after the final authorized commit as well as any
current-content check. Security exceptions need their own narrow human authority;
a scanner finding or passing scan implies no broad suppression or history rewrite.
Apply [sensitive-evidence exclusions](../AGENTS.md#sensitive-evidence), including
keeping scanner-triggering payloads out of remediation prose.

GitLeaks 8.30.1's default history source runs `git log -p -U0 --full-history --all
--diff-filter=tuxdb`. Available refs affect scope; compare local and hosted refs
and scan counts when investigating differences. Full local history can include
more refs than a hosted checkout; do not restrict it to a convenient passing range.
Check required refs are present, without assuming a non-shallow clone contains
all future hosted refs. Hosted pull-request merge commits can add evidence not yet
present locally. The action currently defaults to `latest`; before claiming
version parity, inspect its resolved version and reconcile the local gate's
expected version if it changes. Do not silently use an older scanner or downgrade
the hosted version to obtain a pass.

Offline gate tests verify history invocation, actual config, nonzero propagation,
version mismatch, missing tooling and shallow refusal. To check the real scanner
or a proposed exception, use an isolated temporary clone and synthetic content:

1. Run the gate-equivalent scan before any experimental exception.
2. In the clone only, append the known historical synthetic fixture expression to
   each affected file and another path; create a new local synthetic commit.
3. Include a constructed fake token matching a separate configured rule.
4. Rescan before/after the proposed exact-fingerprint file supplied explicitly
   from outside the repository. Require only the two old fingerprints to disappear;
   all new same-file, other-path and other-rule controls must still fail nonzero.

Never push the control clone or add real credentials. These experiments do not
approve repository policy changes. Run 006-0018 retained this experiment and its
redacted reports outside Git; [results and proposed policy gate](operational-smoke-006-0018.md).

## Python preview parity for a release

On the supported CPython 3.11 macOS arm64 runtime, build the wheel from the
candidate commit and install that artifact into a fresh virtualenv. Replay
the retained metrics fixture through the ordinary CLI in two environments:
the candidate checkout with only the two resolver pins and no Libyears
distribution, and the wheel installation from outside the checkout with
the same pins. Compare schema 4 JSON byte for byte. Require seven of seven
direct Python measurements, a displayed total of 1.17 libyears, and fresh
preview attribution. Verify that a checkout with neither resolver library
keeps its static zero-of-seven result. Record the commit and wheel digest
with the results. [Fixture and acceptance evidence](../specs/009-python-fresh-resolution/reviews.md#run-009-0040--preview-from-a-trusted-checkout)

## Remote scope and hosted follow-up

Only when publication is explicitly authorized under the linked actor policy,
verify the exact reviewed commit set, destination refs and fast-forward conditions.
Read actual remote refs (for example, `git ls-remote REMOTE refs/heads/BRANCH`), not
tracking refs alone. Verify each authorized remote separately after execution.
If only some pushes succeed, report the exact partial state; do not force, rewrite
or expand repair scope. Publication does not establish hosted CI success.

Record the hosted candidate/revision when available and distinguish direct agent
observation from human-supplied reports. Queued runners, infrastructure failure and
executed product-test failure are different outcomes; preserve unknowns and skips.
Pending required jobs leave operational closure pending, while unrelated authorized
local work may continue under [the workflow's evidence rules](../SDD_WORKFLOW.md#operational-smoke-and-publication-evidence).
No job IDs, platform counts or green result may be invented to fill a gap.

Primary references: GitLeaks [history command implementation](https://github.com/gitleaks/gitleaks/blob/v8.30.1/sources/git.go),
[detect compatibility command](https://github.com/gitleaks/gitleaks/blob/v8.30.1/cmd/detect.go)
and [action version input](https://github.com/gacts/gitleaks/blob/v1/action.yml).
