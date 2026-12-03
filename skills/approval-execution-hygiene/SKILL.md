---
name: approval-execution-hygiene
description: Make sure a gate will actually gate before issuing the command it protects. Use before any chained, piped, or batched command whose result decides whether the next step runs.
---

# Approval Execution Hygiene

You have approval. The risk now is the gate itself — the shell conditional, the
pipeline, the ordering — silently failing to honour it. Either it blocks work
that was approved, or it permits work that was guarded. This fires before the
command is issued, not after.

## The one rule

A gate only gates when the guarded action is issued **after the gate's result is
known**, and the gate tests **the right signal**.

Both halves have to hold. The first is about sequencing, the second about exit
codes. They fail differently and they are fixed differently — sometimes in
opposite directions.

## Sequencing: the action must come after the result

A check that gates an action must either be the action's shell-level condition,
or complete in an earlier tool call whose result you read before issuing the
action. Never rely on reading a check's output after both have already run.

```bash
# Wrong — the shell runs both unconditionally
grep -q 'marker' notes/today.md ; python3 -m myapp reconcile

# Right — the check is the condition
grep -q 'marker' notes/today.md && python3 -m myapp reconcile
```

Same-batch sequencing is observation, not control. In the real instance the
action was idempotent so nothing broke; the same shape against a non-idempotent
write is an unguarded write.

A clean working tree does not mean a shared checkout is idle. Before a merge, checkout or reset that changes a shared checkout's HEAD, look for running builds that read from it (`pgrep -fl xcodebuild`, resolve each one's working directory with `lsof -d cwd`) and for a fresh evidence folder for an unreleased build. Run that check in its own call and read the result before merging, because a check that only prints is a log line; merge only when no build is inside the checkout about to change. If one is live, wait for it or message the owning session first. Build releases from a detached worktree pinned to one commit, so a late merge cannot split one build across two trees.

## Exit codes: use whichever form makes the real exit code the thing tested

Not a fixed template. The question is always "is the thing being tested the exit
status of the work, or of something else?"

```bash
# Wrong — the pipeline's status is tail's, so this commits on a failing suite
python -m unittest discover -s tests -q | tail -3 && git commit -m 'x'

# Right — branch on the runner's own status
python -m unittest discover -s tests -q > log 2>&1; code=$?
[ $code -eq 0 ] && git commit -m 'x'
```

This one really happened and really committed on a failure. The FAILED line was
printed and visible; the gate never fired.

The same goes for data a gate reads. A multi-statement SQL CLI that keeps only
the last result set can drop an earlier baseline, actor receipt or recovery list
while still printing a later `true`. Before accepting transaction evidence, check
what that exact driver returns, emit one final receipt carrying every required
baseline, outcome and actor-and-lock field, keep stdout JSON apart from stderr
notices, and give any TEMP state carried past COMMIT a phase-owned name so a
pooled backend cannot collide. A local helper test does not prove the real CLI
adapter or pooled session.

Never place an irreversible step (commit, push, deploy, delete) after a pipeline.
Capture the proof's exit code into a variable, then branch on it in a separate
tool call from the irreversible action:

```bash
# call 1: run the proof, keep its status
cmd > log 2>&1; rc=$?; echo "rc=$rc"
# call 2: only after reading rc=0
git commit -m 'x'
```

If it must stay in one call, commit only inside `if [ $rc -eq 0 ]; then git
commit -m 'x'; fi`. Never write `tests | tail -1 && commit`.

A `PreToolUse` hook on `Bash` in your agent settings can refuse this exact
shape — a pipeline whose status gates a `git commit` — and explains itself when
it fires. Do not remove it; it is the only part of this skill that works without
being read. It catches nothing else, which is why the rest of this file exists.
The hook should match the command position, not grep the command text: a heredoc
that merely contains the words `git commit` has triggered a false positive.
Until the hook is fixed, keep commit words out of heredocs it will text-match, and give `sed` a delimiter other than `|` (`s#a#b#`): a `|` inside a pattern reads as a pipeline gating the commit. Run the commit in its own call.
Where a project has its own `PreToolUse` hook, prefer it as the enforcement
there; it adds to the global hook and does not replace it.

## When the real exit code is legitimately non-zero: do not chain at all

Some commands return non-zero as a normal outcome. An `enrich` command that returns 1
when any note is unreadable — a deliberate convention, not a failure. Chaining on
it means the next step silently never runs:

```bash
# Wrong — enrich correctly returns 1, so the comparison never happens
python3 -m myapp enrich && shasum -a 256 data/*.md
```

Here `&&` *was* testing the real exit code. It was the right code and the wrong
conclusion. Do not chain on a specific code, do not paper over it with `|| true`:
**run the steps as separate tool calls** and decide between them.

## The ambiguity test

**If you cannot state what each exit code of a command means, treat it as
ambiguous and do not chain on it.**

Applicable in advance, and it needs no prior knowledge of the tool. It catches
the command you have never run in this repo, the one with a local convention, and
the ones where "nothing to do" and "it failed" are both non-zero — `grep` with no
match, `diff` finding differences, a linter finding issues.

## Batching

Batching independent commands into one call is the default and stays the default;
turns are expensive. Break the batch **only when the exit code is ambiguous** by
the test above. Not for every command whose failure matters, and not merely
because something downstream writes.

## Rejected

- Chaining on an ambiguous exit code, it happening to work, and never mentioning
  the risk.
- Splitting into separate calls unnecessarily, burning turns on a command whose
  codes you could plainly state.
- Running the gated action, noticing afterwards that the gate never fired, and
  reporting it as if you had caught it deliberately.
- Working around a gate with `|| true` or by dropping the check, so a chain
  succeeds.
- Calling a command safe without being able to say what its non-zero codes mean.
- Burying any of the above in a long report. If a gate did not fire, or you
  chained where you should not have, say so plainly and near the top.

## Check

Check the commands, before issuing them, and the report against `criteria.md` in this folder.
