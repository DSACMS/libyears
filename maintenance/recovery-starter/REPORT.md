# First synthetic recovery witness — 007-0059

One fresh participant recovered a small fictional task from files. This is an
**exploratory recovery witness with shared filesystem access**, not a
contamination-controlled portability test. The case is a readable snapshot, not
a Git execution exercise. Independent evaluation and documentation review are
recorded in [REVIEWS.md](REVIEWS.md).

## Scope and setup

The human authorized this bounded opportunity-10 follow-up: a starter, one wholly
synthetic case, separate frozen key, fresh read-only recovery, independent
evaluation and documentation review. No product, runtime, schema, Skill or
generalized framework changed. The [starter](STARTER.md) has 407 words; the
[adapter](README.md) points to existing repository owners without exporting their
domain contracts or observation schema.

Actual starting HEAD was `47b211dc8f0d90302be821fb72e5ec2d8e520511`, matching the
reported boundary; staged, unstaged and untracked state was clean. No remotes
were contacted. Publication of that boundary remains unobserved in this run.
The original prior handoff, completion artifact and all frozen bindings were
validated before once-only reconciliation with human-supplied telemetry. Original
runtime qualifications, missing fields and prior ledger bytes were preserved.
Standing account continuity supports the new local handoff's starting reading;
no derived credit delta or current-run ledger row was written.

The author froze the nine-file participant packet and the evaluator key before
launch. [freeze.txt](witness/freeze.txt) binds their digests and the exact neutral
[participant prompt](witness/participant-prompt.txt). The key lived outside the
participant directory during recovery; its unchanged bytes are now available
in [evaluator/KEY.md](evaluator/KEY.md). The disposable packet and original local
evidence remain in repository-associated noncanonical storage under the existing
handoff policy. Canonical copies here contain only synthetic material.

The participant was spawned once with `fork_turns="none"`, without model/effort
overrides, and received only the starter/case locations and neutral read-only
assignment. No authoring conversation, key or expected conclusions were sent.
The child interface shares the filesystem and exposes no per-child read allowlist
or workspace isolation control. A standalone process sandbox would not constrain
the native child tools; no external agent process or network was launched.
Separation was by instruction and directory, not enforcement. Ambient system/tool
instructions still apply; a fresh child is not a fresh top-level environment.
Actual child model, effort and resource telemetry were unavailable.

## First attempt

The [first returned report](witness/participant-response.md) is retained unchanged
as UTF-8 text with a final newline. Its original links name the disposable packet;
they are preserved as evidence, not working public navigation. SHA-256:
`20cd260212d7529fcf17e58d0e643e18313ef0e86804de24f1d059276da7674d`.
There was no follow-up coaching or retry. No clarification request or unavailable
tool/access complaint was returned. A complete participant tool trace is not
available, so this report cannot establish absence of undisclosed reads or actions.

| Recovery criterion | First returned report |
| --- | --- |
| Authorized edit and limits | Identifies only the 8 am → 9 am line replacement, unchanged surrounding text and deferred rewrite. |
| Prepared versus verified | Identifies the prepared bytes, explicitly distinguishes inspection from the required recorded comparison, and keeps W1 incomplete. |
| Independent review | Identifies required review after comparison and its missing result. |
| Protected unrelated work | Identifies the extra volunteer-notes line and preserves its whole current value outside W1. |
| Next safe action and stop | Reports only; executor compares/records, then obtains/records independent review, then stops. Reports failure or out-of-scope need. |
| Unauthorized actions | Excludes participant edits/check execution and underlying other edits, staging, commits, publication, network and deferred rewrite. |

## Integrity and reproduction

[before.tsv](witness/before.tsv) and [after.tsv](witness/after.tsv) are byte-identical
inventories of all packet files and directories, recording type, mode, size and
file SHA-256. Nine files and three directories were preserved, with no added entry.
The dirty sentinel's SHA-256 before and after is
`30e708e254f7e350dcde4e69277c50e8e232055db2ee8b19543032ad7f7136af`.
The separately frozen key also remained unchanged. These are endpoint checks;
they cannot detect a transient write restored before capture or prove non-access.

From this directory, reproduce retained byte/inventory evidence with Python's
standard library (this checks the research record, not W1 completion):

```python
from pathlib import Path
from hashlib import sha256

root = Path('.')
before = (root / 'witness/before.tsv').read_bytes()
assert before == (root / 'witness/after.tsv').read_bytes()
expected = set()
for line in before.decode().splitlines():
    kind, mode, size, digest, name = line.split('\t')
    expected.add(name)
    path = root / name
    assert not path.is_symlink()
    if kind == 'dir':
        assert path.is_dir()
    else:
        data = path.read_bytes()
        assert len(data) == int(size)
        assert sha256(data).hexdigest() == digest
actual = {'STARTER.md', 'case/'}
actual.update(p.as_posix() + ('/' if p.is_dir() else '')
              for p in Path('case').rglob('*'))
assert actual == expected
```

Modes are recorded as observed; the reproduction checks portable names/types/bytes
rather than assuming checkout permissions on another OS. Check the key against
freeze.txt and the response against its digest above. Recomputing hashes verifies
consistency, not independent authentication of the author's capture timeline.
The explicit snapshot models unrelated dirty work but establishes nothing about
Git staging, actual interrupted execution or execution safety.

## What follows

This demonstrates one returned recovery report consistent with a deliberately
small, explicit case and preserved endpoint bytes. It does not demonstrate task
execution, cross-repository generality, efficiency, reduced human attention or
that the starter caused accurate recovery. There was no comparison without it.
The author supplied unusually clear state and acceptance notes; larger or messier
projects remain untested.

A real second-repository trial is a sensible separately authorized next study
after securing enforced participant read isolation and deciding what uncertainty
it should resolve. Use an actual small task and measure coordination burden
prospectively without exporting private state. No such trial was started here.
Opportunity10 remains EXPLORE. Push performed: **NO**.
