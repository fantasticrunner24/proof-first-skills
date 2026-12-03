# Contract, scan, invocation and review detail

Contents:
- Standing CONSTRAINTS block — paste into every contract
- RULINGS literals are claims
- Exact-schema validators across every hop
- Conflict-scan extra rows
- Peer sessions and parallel rocks
- Contract-only rock: cite the governing sentence
- Codex invocation: failure table, gateway probe, proof interpreter
- Reviewer-brief clauses
- The build contract — field list, cross-layer fields, BLOCKED, pre-dispatch refresh
- The controller's split
- Charging a defect to a rock
- Fix briefs
- Ledger

Load before writing the first contract or the conflict scan. SKILL.md holds the
one-line rule; this file holds the wording, examples and commands.

## Standing CONSTRAINTS block (paste into EVERY contract)

Repeat it in every contract, not just the first. A later rock that drops a line
gets the failure the line prevents (a builder wrote its own checkpoint into the
ledger when rock 4's contract omitted the line rock 1 had).

```
CONSTRAINTS (standing, every rock):
- The ledger, plan, spec and docs/ are controller-only. Do not edit them.
  Report decisions in OUTPUT under "Deviations"; never label one "Ruling"
  (that word is the controller's).
- Do NOT request sandbox escalation. If the proof fails for environment or
  sandbox reasons, report the failing command and its exact error text and
  stop. The controller runs the proof and decides.
- Sandbox-only failures (verified outside the sandbox by the controller):
  <exact error text, one per line, e.g. "<sandbox-only error A>",
  "<sandbox-only error B>">. Ignore these; the controller's run is the gate.
  (Empty on rock 1 unless a preflight run inside the sandbox found some;
  after rock 1, add every environment-only failure the controller confirmed.)
- For every file in KEY PATHS that already exists: edit existing definitions in
  place; never overwrite the file wholesale or drop content you were not asked
  to change, and never leave two definitions of one name. Append only genuinely
  new code (new test classes at the end of test files). Never apply grid/flex
  layout directly to a <details> element; wrap its children.
- Do NOT run any memory recall step; the contract carries all context.
  (A recall inside the sandbox fails with "Cannot open the stable writer lock
  file (EPERM)" and the builder stops BLOCKED.)
- Read with read-only shell (cat, sed -n, rg, grep, ls). Swift/Xcode rocks: change files only with your edit/patch tool; do not run swift, xcodebuild or simctl.
- Do NOT run git commit.
```

Controller follow-ups that go with the block:

- When the run includes a live or published write (a cloud source phase, a
  test-root publication), the first brief names local code or manifest
  preparation and each live write as separate permissions. One controller holds
  the publication lease and requires the reviewed script or artifact hashes
  before each live phase. Plan approval alone never lets a builder run a later
  live step, even against a synthetic destination.
- Before rock 1, run the suite once inside the builder's sandbox (a hard
  precondition for compiled rocks; template in SKILL.md Preconditions 3);
  record the sandbox-only failures in the ledger and feed them to the block.
- Diff every new file against HEAD before review: builders overwrite files they
  think are new (a test file already held two other tests). After each build,
  grep top-level def/class/assignment names in modified modules for duplicates:
  passing tests can hide shadowed definitions.
- Device-only rocks (code that runs only on device or under a provider such as
  FileProvider or the OS sandbox): the contract requires, before the first
  device trial, a stage-labelled error carrying file facts (type, mode, flags,
  size or errno, error domain and code in user-facing text) on every step, and
  the deciding logic extracted into a host-testable function tested with
  existing and not-yet-existing paths.
- SwiftUI rock that adds modifiers to an already long `body` chain: the contract tells the builder to put the new modifiers in a separate computed property or ViewModifier. A builder that cannot run xcodebuild cannot see "unable to type-check this expression in reasonable time", and the Mac build skips `#if os(iOS)` branches, so only the iOS build shows it. A split property that mixes `let` lines and `#if` needs an explicit `return`.
- Ledger checklist: record any sandbox escalation the builder took (it appears
  only in the report's Deviations).
- When the controller hand-fixes a builder mistake that is a language or tooling
  rule, not a design choice, add it to the standing CONSTRAINTS block that same
  round as one line, "never X; do Y instead", with a grep the builder runs
  before reporting (e.g. `grep -n 'XCTUnwrap(await' tests`). A fix recorded only
  in the ledger recurs. A fixture trap already seen (a test that keeps a context
  but not the container that owns it) is such a rule: a builder that may not
  compile hands code back unrun.
- Treat known sandbox-only error lines in a Codex proof as sandbox noise;
  never accept a Codex proof count as the proof.

## RULINGS literals are claims

A RULING that names a selector, a literal href, or a list of keys is the
controller's unreviewed code. Add to the contract: "These literals are claims.
Verify each against the cascade / the sibling template blocks / every key prefix
in the file, and report if one is wrong. Do not transcribe blindly." Examples
that reached review: a CSS rule named literally that lost the cascade to a later
same-specificity rule; a fold selector enumerated by prefix that missed a third
group; a favicon href written out verbatim that ignored the sibling block.

Mechanisms get the same check: a ruling that names a lock, queue, serialisation
or retry mechanism says "implement unless it conflicts with an existing guard;
report the conflict", and the conflict scan gets a row per such ruling naming
the guard it interacts with. A ruling that applies one plan bullet's pattern to
sibling methods quotes the plan sentence for each method named; a method the
plan does not cover is dropped or marked "controller extension" (a read must not
bump a revision). A ruling that removes or hides a control quotes, beside it, the
sentence of the spec's "what the user sees" section that authorizes the removal;
with no governing sentence it is labelled "controller extension". A ruling that adds a success path to a function that refuses
keys it on the specific trigger it fixes and lists, as must-stay-green, every
existing test asserting that function refuses. A ruling that pins a literal
for a named worked case says "seed exactly these fields and nothing else; do not
reuse a shared seed helper", or requires the test to assert the value before the
operation under test as well as after.

## Exact-schema validators across every hop

When a change adds a field or shape that crosses layers (page script, extension,
host, server), the contract requires:

1. A grep for every exact-key or field-set check across ALL layers the message
   crosses. Patterns: `set(x) !=`, `Object.keys(...).join`, frozen field tuples,
   `additionalProperties: false`.
2. A list of each hit as touched or untouched, with the grep line as evidence.
3. One test that pushes the new shape through every hop end to end, and for each bound a validator enforces (counts, lengths), one producer-side test driven at the configuration that maximises it (settings, caps, long text), not default fixtures.

```
grep -rnE 'set\([a-z_]+\) *!=|Object\.keys\(.*\)\.join|additionalProperties' <src dirs>
```

A brief that says "the host is unchanged" is a claim; the host had its own
key-set check and the first live click failed with a schema mismatch.

## Conflict-scan extra rows

Add these row types to the ledger table, beyond the two the skill already names:

- **Environment-sensitive tests.** A task that reads `os.environ` (settings,
  flags) names the fixture that scrubs those names, and the new names appear in
  it (or the fixture derives from the registry). The fixture file is often
  outside KEY PATHS; put it in. Settings rocks get a polluted-env run (vars
  exported) in the reviewer brief.
- **Literal-test fixture values vs callee preconditions.** For each plan-literal
  test, check every fixture value against what the callee indexes into (records
  dict it looks up in), orders by (timestamps against the fixture's own
  `created_at`), and requires. Any transaction or ordering claim in the spec
  gets a two-line probe first (e.g. sqlite savepoint with and without an outer
  transaction) before it is accepted.
- **Parser fixtures from real input.** For a parser of messy input (OCR,
  scraped HTML, logs) the fixture is a read-only capture of the real input with
  every field the parser consumes. Synthetic fields only for cases the sample
  lacks, labelled as such. When the input is personal data (health, finance,
  identity), the capture is used only locally to check the parser: committed
  fixtures, comments and UI hint text keep its shapes with invented values, and
  the diff is grepped for the real values before commit.
- **Runtime semantics deferred to "verify live".** Build a disposable fixture in
  the real runtime first: the smallest inputs covering each case (missing, null,
  set), read back by you (GUI automation or CLI), not by asking the owner. Record
  the result in the ledger as the ruling's evidence. Never make the owner's real
  view the probe.
- **Endpoint probes record bytes.** Record response byte size at the intended
  page size and compare it with every cap (per-response, per-run, timeout); size
  the page count from that. Shape alone passed a probe that then hit a 2 MB cap.
- **Templates and static files that tests read as text.** For each changed
  template or static file, grep the tests for its file name and for
  script-slicing patterns (`runInNewContext`, `vm.`, the template name); add
  every hit to that rock's PROOF and list the stubs' required globals in the
  contract. Importers alone miss them (a base-template script change broke a vm
  test whose stub body had no `dataset`, seen only at the final full gate).
- **Narrow-container precedent.** Does a new layout inherit an existing
  narrow-container fix (e.g. another view hides secondary controls in narrow
  columns)? Name it or rule it out.
- **Every allowed item state has a screen.** For each state the data model
  allows (done with no day and no project, say), name the screen or list that
  shows it. Per-rock reviews check their own screen's rule and miss a state that
  no screen lists.
- **New test files compile before rock 1.** For each new test file, grep the
  test target for every top-level type and helper name it declares (a reused
  fixture class name was an invalid redeclaration). For compiled languages,
  compile the plan's new test files once on a scratch copy; errors for symbols
  the rocks will add are expected, every other error is a plan defect. For a
  test that counts calls, trace the real call count of the path under test (a
  launch ran two flushes; the test assumed one).
- **"Never changes" assumptions.** A ruling that rests on a stored field being
  immutable or set once gets a row listing every writer of that field across the
  codebase, with file:line, before the rock is built (the edit sheet moved a
  "never moved" field and only the whole-branch review saw it).

## Dependency identities and finite accounting

Use the existing controller-owned ledger, or the quick-fix lane's compact
record. Per rock record directed prerequisites and consumed interfaces,
authorized shared-path changes, current source identity, covering independent
review/proof identities, acceptance state, original builder ID and correction
usage. Record the frozen plan identity, all applicable task and whole-plan
limits/usage, and final gate identity in the same record. The conflict scan
rejects missing or cyclic prerequisites and names the evidence covering each
consumed interface.

An identity includes the commit/base plus scoped diff and new-file hashes, or
source snapshot hashes without Git; also bind frozen acceptance/fixture
identities and the relevant tested environment. At dispatch/resume and after
shared-path changes, compare actual identities with accepted ones. Missing,
stale or unknown prerequisite acceptance blocks dependent dispatch. An
unrelated whole-tree head change need not invalidate unchanged isolated scope
at rock dispatch; this optimization never waives the existing base-movement
full-proof or release rules in SKILL.md and proof-and-release.md.

Any relevant change invalidates its covering source review/proof and affected
acceptance, including transitive dependents and an explicitly planned shared
edit; retain unaffected acceptance. A parallel consumer cannot rely on a
prerequisite actively being changed; unrelated disjoint rocks retain their
existing parallel eligibility. Re-establish covering independent review and
controller-run default/new-interface proof, accept prerequisites at their
current identities, then renew affected dependent acceptance before further
dependent dispatch or final acceptance. Current covering review is required;
this does not replace existing reviewer reuse policy. An authorized shared edit
in a rock's initial build remains an initial change, not a correction merely
because it requires revalidation.

Attribute defects to the introducing change/rock, not the original file author.
Resume that rock's original builder when supported within its authorized scope;
existing declared-crew, refusal/quota fallback, timeout inspection and recovery
rules still govern. Record any replacement reason, new worker identity and
continuity break; ownership, counters and acceptance history survive. If
attribution or compatible scope is ambiguous, checkpoint and adjudicate/repair
the plan under existing grants before assigning work.

Preflight fixes finite per-rock and whole-plan limits for corrections, actual
builder invocations, reviewer calls, proof runs and elapsed time. Derive the
dispatch cap from the plan's own counts (rocks x 2, plus 1 branch review, plus
whole-plan fix-round cap x 2 for fix and re-review; continuations count) and
write the arithmetic on the ledger line; a cap below rocks x 2 + 1 is a
guaranteed mid-run stop, and one below the full sum contradicts the fix-round
cap. Do not invent universal numeric defaults. Count every additional content-changing builder
invocation after a rock's initial build as a correction against that rock and
the whole-plan pool, including deliberate mutations and integrated-review
fixes. Every invocation, including failed calls/retries and no-content turns,
consumes its applicable call/time limits; revalidation review/proof consumes
its corresponding limits even without implementation changes. Reserve/check
remaining capacity before dispatch and reconcile actual use after return.
Uncertain partial writes require inspection, reconciliation and conservative
accounting before another dispatch; unknown output is never a free turn.
Exhaustion of either applicable task or plan bound checkpoints the unresolved
state even when another rock has unused allowance. A new worker, resumed
session or final-review phase cannot reset counters or create a free pool;
existing diagnosis and approved budget/scope extension routes remain.

## Peer sessions and parallel rocks

- At the clean-tree check, list peer agents on the same repo (ListAgents) and
  name them. Ask each for its file footprint; record it in the ledger. Tell each
  builder which files a concurrent rock or peer owns.
- Any replace on a file a peer is editing is scoped to the exact hunk (replace
  once, with an assert), never a global sed. A failure you did not expect gets
  `git stash` on YOUR paths only before attribution; never a whole-tree stash.
- Parallel rocks run only when their file sets are disjoint AND both lists are
  written to the ledger before launch. Any red in a shared-tree proof is
  attributed by file before it is called a failure or a flake.
- Staging when a file holds foreign hunks: see references/proof-and-release.md.

## Contract-only rock: cite the governing sentence

Before announcing a contract-only rock, grep the specs, plans and ledgers for the
touched feature. Cite the governing sentence (file and line) in the contract's
SPEC line. If nothing exists, say so in the contract. The owner should not have to
ask "is there a spec for this?".

## Codex invocation: failure table

| Symptom | Cause | Action |
|---|---|---|
| `-o` file missing or empty, exit 0, stream ~hundreds of bytes | quota or turn failure hidden by `2>/dev/null` | FIRST step: `head -c 600 "$STREAM"`; `grep -e 'turn.failed' -e 'usage limit' "$STREAM"`. Quota hit: switch the builder seat to a Claude subagent under the same contract; do not relaunch Codex. |
| Hang ~10 min, "Reading additional input from stdin..." | one-shot prompt given as an argument with stdin left open | Add `< /dev/null` (the file-on-stdin form already closes stdin). |
| Exit 0, no artifact, text like "approve this design and I'll build it" | Codex loaded a brainstorming gate | Open the prompt with the approval preamble below. Exit 0 with no artifact is a gate stall, not success. |
| Harness/classifier refuses the Codex call (e.g. `--approve-for-me` as an unsafe agent) | permission policy | Do not retry or rephrase. Record the refusal in the ledger, switch to the named fallback (Claude subagent confined to the worktree, no git), and tell the user which permission rule would restore Codex (a project `.claude/settings.json` allow rule added mid-session is not loaded until restart). |
| Gateway probe fails (model id rejected, auth, catalog) | gateway, not transport | See bounded probe below. |
| `codex:codex-rescue` subagent "finishes" in seconds and returns only a background job id | the companion task keeps running in the background | Not done. Wait in one bounded background call, `node <codex plugin root>/scripts/codex-companion.mjs status <job-id> --wait --timeout-ms <cap> --cwd <repo>`, until a terminal state, then fetch `result <job-id> --cwd <repo>` before verifying. |

Success is the artifact existing and the controller's proof passing, never the
exit code alone.

One-shot form (prompt as argument), non-interactive shell:

```
codex exec --skip-git-repo-check --json -o out.txt "$PROMPT" < /dev/null > stream.jsonl 2>/dev/null
```

Approval preamble, first line of the prompt:

```
APPROVED BUILD CONTRACT: do not brainstorm, do not ask for approval, do not
present a design. Build <artifact path> now and run the proof (Swift/Xcode
rocks: write code only; the controller runs the proof).
```

**Bounded gateway probe.** (1) Run the gateway's own one-shot chat CLI with the
exact model id first (e.g. `<gateway> chat -m <id>`); it exercises auth and
catalog without Codex. (2) If the id is rejected, read ids from the gateway's
real `/v1/models` (needs its API key) instead of guessing variants. (3) Cap at 2
attempts / 10 minutes, then take the pre-declared fallback and log the gateway
facts for a separate repair task. Known: Codex >= 0.153 needs
`wire_api="responses"`, not `"chat"`.

**Proof interpreter.** The proof runs with the project's own interpreter (repo
venv), and the baseline count is checked against the last known count: system
python gave fewer tests plus import errors against a clean run in the venv.

## Reviewer-brief clauses

Add the ones that apply to the rock.

- **Pattern edit over a real file** (regex over a config, a Base, a frontmatter
  block): a READ-ONLY count of what the pattern matches in the real file, with
  the counts in the report. The fixture matched the code's assumption; the real
  file had 3 of 23 views with an order list.
- **Feature riding an existing lookup or read path:** before release, run the
  feature's full read path (not only the new code) read-only over every live
  record it will touch and report pass/fail counts. One malformed archived
  record made every lookup fail (48 of 48 refused), seen only at the owner's
  first try. A contract that says "use the existing X" has the controller check
  what X costs first (an existing by-id lookup was itself a full fetch).
- **Concurrency-model change** (connections, locks, workers, async): enumerate
  every read-then-write sequence and every I/O call inside a transaction across
  the whole codebase, not just the diff, each proved with a two-connection
  script and a measurement (e.g. 297/300 races, network call under the write
  lock failing at 5 s). List every lock or concurrency primitive the builder
  added beyond the plan and measure each under a stopped holder (SIGSTOP; an
  unbounded wait is an iOS 0xdead10cc risk). "At most one X" (idempotent
  action): list every state that re-offers it, retry queues and background
  flushes included, and for each whether an earlier attempt can still complete
  on its own, and put the guard in the store or service, not the button;
  a duplicate call succeeds as a no-op.
- **Schema-invariant change:** exhaustive before/after enumeration of the
  affected combinations (a relaxation stated in prose was implemented ~4x wider:
  77 flips vs 18 authorized) plus a read-only pass over the real records. The
  ruling names the exact combinations allowed. A ruling that says "make the
  record valid" also names every function that reads those fields to decide
  behaviour (selection, eligibility, ordering) and requires a before/after
  comparison of that function's answer over copies of the real records; the
  controller checks the described target state against a read-only count of
  real records before writing the ruling.
- **Parser or migration on a launch or open path:** the reviewer fuzzes it for
  traps (combining marks, emoji modifiers, BOM, CRLF, non-ASCII digits) and
  treats any reachable trap as Critical. Check that values are read from the
  same representation that was validated (a byte-checked digit run read as
  Characters trapped on a force-unwrap and would have crashed every launch).
- **New UI control** (or an existing one that becomes newly visible): one live click on a scratch server before approval. Route
  tests cannot see an htmx submitter that drops `hx-vals`. Trace the control's
  action to the first state guard it hits and state the input under which the
  guard passes (a retry button was a no-op behind an early-return guard); where
  a live click is impossible (device-only app), require that trace instead.
- **Events, focus, dialogs, gestures:** markup-only tests cannot prove them.
  The reviewer measures in real Chromium and WebKit with mouse and touch
  emulation, names each interaction claim it measured, and re-checks every fix
  in the same engines. State dismissed by a broadcast notification (saves,
  remote change, focus) that the same view's own action can post: the contract
  names that self-trigger case, the runtime proof exercises it, and the reviewer
  flags "dismiss on notification X" when the action posts X (delivery order
  against state set in the same action is not guaranteed, so prove it at
  runtime, not by reading).
- **Threshold, metric or filter change:** a measured keep/drop table from real
  data plus synthetic edge cases, the chosen margin and a runnable assert; the
  controller diffs before/after output and inspects every removed item. When the
  plan states the threshold (cache if over 16 ms), the measured number decides;
  "agent choice" covers only what the plan leaves open, and a deviation is a
  ruling that quotes the number.
- **Dedup or "never create a second record" rule** (per rock and again over the
  whole branch at close-out): enumerate every place a
  record can move over its lifecycle (promotion, archive, rename, offload) by
  reading the workflows that move it, and test the rule against copies of each.
- **Test pinning an ordering, dedup or guard rule:** for each pinned rule, would
  the test still pass with the rule deleted? Mutate a copy and report the result;
  a fixture already in the expected order, or a stable sort, hides a missing
  tie-break.
- **Config key pointing at owner-editable content** (notes, folders, files):
  ask what happens when it is renamed, deleted or offloaded; it degrades (drop
  with a logged warning), never fails startup; indispensable configuration the
  service cannot run without may still fail startup.
- **Stored field given new meaning** (attribution, ownership, audit): list every
  writer of the field and confirm none rewrites it with different semantics;
  likewise trace every writer before accepting a fix that changes how a state
  value is interpreted. Path or boundary checks: measure every guard against a
  missing leaf under a symlinked prefix.
- **New test harness for a stateful app object:** ask what work runs after the
  object reports ready (launch flush, first refresh) and whether every test
  waits for it (ready + idle + end-of-launch status); a ready flag is not
  quiescence. The controller runs a new suite at least three times before
  accepting it; one green run does not prove it. When the code under test
  iterates a dictionary or set, repeated runs prove little (per-process order):
  the contract asks for many distinct keys in one test, and the reviewer applies
  the pinned-rule check above to each test.
- **"Unchanged layer" claims in the brief:** verify them (grep the layer); do not
  accept the brief's word.
- **Read-only or cache-only action:** it includes the work it triggers. Trace
  the reactive consumers of its cache or revision updates (reader tasks, native
  reads that repair a projection), check that it refuses incompatible in-flight
  work before the first await, and verify the native call boundary and pending
  drafts and operations, not only that the method contains no save call.
- **User-typed state moved out of a view** (draft, cache, hoisted edit buffer)
  over versioned or concurrently edited storage: the draft stores the base
  revision and baseline it was typed against. Trace one save after reapplying
  it onto newer storage and confirm the conflict check sees that revision, not
  the freshly loaded one. Plan vet asks the same before the rock starts.
- **Component another rock will portal or mount outside the app root:** its
  contract names which rock supplies font and colour across the portal boundary.
  The reviewer renders it as a direct child of a bare body (no inherited font,
  colour or theme class) in both light and dark, and reports the computed
  font-family and the scrim or overlay colour against the page. A harness that
  wraps it in a styled root hides exactly the defect the move creates.
- After a plan-mandated defect is fixed, tell the next builder and reviewer to
  check sibling modules for the same class, and name the class (see Fix rounds).

## The build contract

Write it to a file and feed it on stdin. Write the file with the Write tool (or a
quoted heredoc, `<<'EOF'`, never an unquoted one) and add the standing
CONSTRAINTS block by a separate append: an unquoted heredoc turned a backticked
path into a command substitution and the contract line lost its subject. Read
the file back and grep it for doubled spaces and empty backtick spans before
dispatch. It carries:

```
MODEL: the builder model and reasoning level (for Codex, read from
  ~/.codex/config.toml and say whether it is pinned on the command line or the
  config default). The ledger's crew line repeats it; if it differs from what
  the user named, say so before dispatching.
GOAL: one paragraph — what done looks like for THIS rock.
SPEC: Read <plan path>, sections "<Task N>"…"<Task M>". Frozen and already
  reviewed. Implement exactly, tests verbatim. If a detail is impossible as
  written but the intent is unambiguous, implement the closest faithful version
  and report the deviation. If the impossibility is MATERIAL — it would change
  behavior, scope, or an interface — stop and output `BLOCKED: <reason>`.
  Do not redesign.
STATE: what earlier rocks already landed, in the terms this rock consumes;
  declared prerequisite rocks/interfaces and their current accepted identities.
RULINGS: your resolutions of anything ambiguous in the plan text, as binding
  amendments. A literal in a ruling (selector, href, key list) is a claim the
  builder verifies and reports on, not text to transcribe.
KEY PATHS: files to create, modify, and read first.
CONSTRAINTS: the project's standing rules, the do-not-touch list, and
  "do NOT run git commit". Also: "A red suite is never done. If a test the
  brief did not name fails because of the intended change, do not edit it and
  do not report DONE — report DONE_WITH_CONCERNS with the test names and the
  diff you would make." A prohibition (don't edit tests) without its
  replacement action (stop and report) gets satisfied to the letter while the
  invariant it protects (green before done) is violated. Before writing the
  brief, grep the test files and the controller's proof harness (untracked
  scripts too) for the old strings the change replaces, name every assertion
  it will invalidate, and update or flag the harness ones before the proof
  re-run. Paste the standing CONSTRAINTS block from
  `references/contract-and-scan.md` into every contract, not just the first:
  ledger/plan/spec/docs are controller-only, no sandbox escalation, sandbox-only
  failures named by exact error text, edit existing definitions in place (never two
  definitions of one name).
NON-GOALS: every other rock, named.
PROOF: the exact command, with its full output required in the report; the
  applicable project guide/journey and expected evidence, or a justified
  existing-check fallback when no guide fits. For each ordering, dedup or guard
  rule a test pins, also the red-run output: the test failing with the rule
  removed or the input reversed. A scoped filter (-only-testing, -k) is built
  from the class list, not the file name: every test class declared in each
  touched test file (grep the class declarations) plus every class that hosts
  the changed view, or the whole test target; the contract states what the
  filter leaves out.
OUTPUT: files changed one line each, proof output, deviations with reasons.
```

When a change adds a field that crosses layers, the contract requires a grep of
every exact-key or field-set validator across all hops, each listed touched or
untouched, plus one end-to-end test through every hop.

A `BLOCKED` report is the contract working, not failing: the builder found a
defect in the plan. Rule on it, amend the constraint, resume the same session.

Before each queued rock or resume, refresh the canonical project state,
branch/worktree, current diff, ledger, and active writers. Skip work already
completed elsewhere. Confirm prerequisite proof still applies before dispatch;
do not replay an obsolete queue from memory. A completion notification is not
proof that the worker stopped writing or met acceptance criteria.

## The controller's split

This is the rule that keeps the pipeline affordable. When a reviewer has
already read a diff in full, your copy of that read is the expensive one: the
reviewer's context is isolated and discarded, yours is permanent and re-read on
every later turn.

**Always yours, never delegated:**
- Running the proof command. A pasted proof is a claim, not evidence. A
  reviewer's "it compiles" or "it passes" is the same kind of claim: the brief
  asks the reviewer to label each claim "ran" or "read", and only your own build
  confirms either. A filtered run (-only-testing, -k) asserts a non-zero
  executed count for the target and takes its filter as an array, never one
  shell variable; "succeeded" with zero tests executed is a failed probe. A
  mutation the suite survives is not yet a weak test: grep for every other path
  that produces the same outcome, mutate them together as one combined row, and
  call the test weak only if that still passes. When the mutated code changes no
  result at all (the platform already does it), the code is dead: default to
  deleting it, re-run the suite and record the decision; a test kept only to
  pin that behaviour says so in its comment.
- Adjudicating findings and recording rulings.
- Cross-rock coherence — whether this rock's fix contradicts an earlier one.
- The diff stat, and any file spanning task boundaries.

**Conditional:** the full-diff read. Do it when no reviewer covered that range,
when the reviewer reports low confidence, or when the change touches something
irreversible. Otherwise read what the reviewer flagged and move on. When the
user makes the controller the reviewer, the full source diff read (not the test
summary) is mandatory, plus at least one independent probe of the riskiest
path on a temp copy and, for UI rocks, a live check at both widths; record in
the ledger that the review seat was the controller.

## Charging a defect to a rock

Charge a defect to the rock whose change introduced it, not file ancestry or
the currently active rock. Prefer its original builder under the existing
Invocation resume/fallback/recovery rules; replacements retain responsibility,
counters and acceptance history, with the reason and continuity break recorded.
Ambiguous attribution or incompatible authorized scope requires a checkpoint
and plan adjudication under existing grants. Integrated-review fixes consume
that rock's allowance and the same whole-plan pool; neither phase nor worker
changes create free rounds. Apply the reference accounting and renewal rules
before dispatching again.

## Fix briefs

A fix brief states what the covering test must prove — inputs, expected
summary, expected side effects — and leaves mock mechanics to the builder, or
says it in words ("make the first call raise and let the second through").
Code in a brief is a ruling, and a wrong ruling costs a deviation report; the
builder is closer to the runtime than the brief. When the builder corrects a
mock you specified, check its reason before overruling; a builder's claim that a
ruling's literal is wrong gets the cheapest check (a grep, one query) before you
rule or spend a fix round. A ruling that requires a
performance test specifies a relative check against a baseline measured in the
same test (for example best-of-3 with and without the feature, limit 3x baseline
plus a margin), never an absolute millisecond limit, and states its sensitivity:
the measured bad case must fail it. A ruling that requires a race test asks for a deterministic one, recorded failing with the fix reverted. A ruling that contains a formula (layout, clamping, rounding) is hand-traced by the controller on the reviewer's own failing cases plus both boundary values, and the trace is written into the ruling; a ruling whose trace still shows the failure does not go out.

## Ledger

One file per plan at `docs/superpowers/ledgers/<plan basename>.md` in the
project repo (if that folder already holds a ledger for the plan under its own
suffix, such as `-ledger.md`, use it), created during preconditions before
rock 1, so a plan with no ledger always means never built; if the project keeps
its own record (e.g. docs/plans plus CHANGELOG), say so in the first line and
still create the ledger there. First line names the plan path. Append: the
conflict-scan table, every `Ruling:` line, each rock's fix rounds, and a
completion line with the commit range or verified uncommitted artifact
identity. Every rock outside the quick-fix lane, contract-only and small CSS
rocks included, keeps the ledger complete enough to back out from: before the
first edit, the baseline commit (or a source snapshot with checksums where
there is no git) and the files the rock may touch; then each builder
deviation, the reviewer's findings with what was fixed or accepted and why,
every proof command with its count, live-verification evidence, concurrent
writes by other sessions, and a Backtracking section with the exact
`git diff <baseline> -- <files>` and `git checkout <baseline> -- <files>`
commands (or the snapshot restore) plus untracked files to delete. Update it
before presenting for approval; never present a rock whose ledger lags the
tree. Copy each decision-bearing report (vet verdict, review verdict, baseline
test log) into the ledger's folder when it is produced, not at closeout;
scratch storage is not durable across days. Append an entry with one `cat >> file <<'EOF' ... EOF` and nothing before it (an unfed `cat >>` waits on stdin until the timeout and the lines after it never run); after any interrupted write, grep for the entry's marker before appending again. After a context compaction, trust the ledger and `git log` over memory.

Record prerequisite/interface and source/review/proof identities, acceptance,
original builder IDs, correction and call usage, plan limits and final gate
identity here, following `references/contract-and-scan.md`. Final acceptance
requires renewed covering review/proof and dependent acceptance at the current
identity; final findings remain charged to their introducing rock and plan.
