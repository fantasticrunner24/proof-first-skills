---
name: rf-sdd-pipeline
description: Execute an already-written implementation plan by handing rocks to Codex, checking each with a reviewer subagent, and verifying by running the proof yourself. Use when the user has a frozen plan or spec file and asks to execute, build, or ship it with Codex, a builder/checker crew, or a named model crew ("codex builds, opus checks"), or asks to run Rocket Fuel over a superpowers plan, including phrasings like "loop it", "with loop-engineering" or "and verify at the end" (both are already part of this pipeline). Owns the seam between rocket-fuel and superpowers:subagent-driven-development — rock grouping, build contracts, reviewer briefs, the controller/reviewer split, and the recovery ledger. Also use for a small bounded fix (one or two files, a few tests) the user wants delegated to Codex with no plan file, run as one rock from a written contract. Do NOT use for writing a multi-rock plan (use superpowers:writing-plans), for reviewing a PR, or from a Codex session.
---

# RF-SDD Pipeline

Execute a frozen plan with a three-seat crew: a builder that writes code, a
reviewer that reads it, and you — the controller — who verifies by running the
proof and decides what happens next.

**Announce at start:** "Using rf-sdd-pipeline to execute <plan path>." In the
same message, say that loop-engineering governs the fix rounds (name the
per-rock fix budget) and that verify-change, or the project's verify-<project>,
runs on the whole branch before the release gate, so the owner never has to ask
for either. A quick-fix-lane rock keeps the short announce. Then
name the crew before offering execution options: which model or gateway builds
each task, which model reviews, who controls, and invite the user to override.
When the user names a crew, use exactly that crew and state the mapping back
before starting. Default crew when the user names none: Sonnet builds, Opus
reviews each task and the branch, Haiku does mechanical edits and tiny
re-reviews, you adjudicate and run the proof; record it as a preflight ruling
and name the model on every dispatch. Name this default crew in the
announcement; never infer a Codex builder from an earlier build's ledger or
project precedent, and cite the project record or owner note when one sets a
standing crew preference. The only exception: a contract-only rock whose
contract is already on disk, with Codex quota known good, gets Codex
recommended as builder and self-build offered only as the alternative — diff
size never argues for self-build; proceed on a one-word go. Put a named model
in the builder seat only when the user says it builds ("X builds", "build with
X"); "get X on <stage>" asks for X's read-only review of that stage's artifact,
reported to the user, with the standing crew building. If a named builder is
an external gateway or local model, run
a one-turn probe first, state the per-turn cost in time, name the fallback
model that takes over if the probe or the first task fails, and record the
outcome in the ledger.

**Reviewer-gated grant.** When the owner says "have X vet it, then build if it
says okay", log the grant in the project record; on READY, or READY WITH
AMENDMENTS once the re-vet rule in Preconditions 2 is satisfied, fold the
amendments into the contracts as rulings and proceed through build, review and
the authorized delivery endpoint without a separate go; on NOT READY stop and
report. Offer the same process as an option when a later similar build starts.
A new privacy, network or data-deletion surface still goes back to the owner.

## Loop discipline and project verification

**Host boundary:** RF-SDD requires a Claude controller. From a Codex session, do not execute this pipeline even if reviewer tools are available; use your normal coding workflow and loop-engineering directly within their consent and delegation rules. A Codex builder receives its rock contract, not an instruction to become the RF controller.

An authorized RF-SDD run already includes its scoped review/fix rounds. Apply `loop-engineering` discipline inside those rounds, not as another orchestrator, queue, or ledger, and do not request a second Loop opt-in per rock or failure. Record the finite task-sized budget, including allowed fix rounds, during preflight in the existing ledger or quick-fix record. Preserve stricter owner limits across resumes. Each correction tests an evidence-backed hypothesis; record proof before keeping/discarding it. A UI bug seen only at runtime gets a cheap diagnostic bisect before the fix brief (a temporary on-screen readout, one modifier removed per build, source restored after each), and the brief states the measured cause. Diagnose a shared assumption after two failed fixes rather than repeating it.

Preflight also fixes whole-plan correction, invocation, review/proof and elapsed-time
limits alongside each rock's limits; all resumes retain stricter owner bounds.
Use the dependency/accounting rules in `references/contract-and-scan.md` within
the existing ledger (or compact quick-fix record), with no separate state store.

Use the project's verification guides to select the existing guide and relevant journey for each rock's PROOF, alongside its exact runnable command and expected evidence. If no guide fits, name the justified existing-check fallback and record the gap. Guide/ledger amendments remain controller-only; the builder reports gaps. Keep the builder/reviewer/controller seats, controller-run decisive proof, Swift/Xcode proof exception, fixed acceptance criteria, and release gates unchanged. Missing required evidence is incomplete, not a reason to weaken the check.

Before sending the owner any device trial, acceptance check or manual file action, or any message that asks the owner to approve or choose, at any point in the run, read `references/proof-and-release.md`: Owner-run path (the Owner-run trials and manual steps block) and Owner-facing messages.

## Preconditions (check before anything else)

0. You can dispatch an independent reviewer subagent on this host. Check your
   own record of which hosts can do this, if you keep one: a
   host marked verified passes; if unverified or missing, try one trivial
   read-only reviewer dispatch and stop only if that fails, telling the user
   which host can take the controller seat. A builder reviewing its own work
   is not a reviewer.
1. A written plan file exists and is frozen, or the work fits one rock and
   the user asked to delegate it. For the one-rock case, the build contract is
   the spec: GOAL states exactly what changes, RULINGS carry the code points
   and test expectations a plan would have held, and the ledger records that
   the rock ran contract-only and why. Outside the quick-fix lane, before the
   first code or test edit, write the contract file under
   `docs/superpowers/contracts/` (beside the ledger where the repo has no
   contracts folder) and append a build-pending rock entry to the ledger; show
   both paths, then ask who builds. Approval of a chat-only design is not
   approval to skip the written contract. Before announcing a contract-only
   rock, grep specs, plans and ledgers for the feature: say in the announcement
   which file and line already fix the intent, quote the governing sentence in
   SPEC, and record in the ledger that only the fix needed a contract — or say
   explicitly that nothing covers it. The owner should never have to ask
   whether a spec exists.
   **Quick-fix lane:** a one-rock fix that touches at most two files, has no
   plan, and does not touch persistence, migrations, money, deletion, or auth
   keeps no contract file and no separate ledger file. The contract goes in the builder brief; its
   outcome (baseline hash, files touched, proof command and result, rulings, review findings, deferred
   minors, and the `git checkout <baseline> -- <files>` back-out) goes in the commit message and one
   line in the project record. When no commit is authorized, keep it in the task result and project
   record. It still gets a reviewer and the controller's proof. Anything outside those limits, or a fix
   that spans sessions, keeps the file ledger. The lane only removes paperwork: live-data work keeps its
   backup, its read-only probe of the real data, and its own explicit owner approval before touching
   production, whatever the rock's size.
   Do not require the user to author a plan for work that fits one rock. A multi-rock job with no plan
   → stop, use `superpowers:writing-plans` first. A plan that came through rocket-fuel must already
   carry its decisions table, its "Kept despite pushback" section, and its vet-pass record; refuse one
   that lacks them rather than recreating those gates here. This skill
   never writes the plan. If a new task is agreed mid-run, appending it to the plan and launching its
   build are two separate actions with the user between them: append it, show what it says as a short
   behaviour spec (what it is and where it sits, what each state or input does, what the user sees, its
   scope, what it deliberately does not do, and whether it reuses an existing route or flag — never a
   one-line yes/no), and stop for go / skip. A build contract is only valid against plan text the user
   has had a chance to read — bundling them means the spec is authored and executed in the same breath
   by the same party, which is the failure the builder/reviewer split exists to prevent. Approval of an
   idea earlier in the session is not approval of the task text. When the owner raises a new need or
   feature idea mid-build, run a read-only investigation of current behaviour, then log the whole
   finding in the project's roadmap (current-behaviour table with limits and file:line, workaround,
   proposals, open design questions, gate) plus a cross-project pointer in each affected project
   record, and commit it (under the run's commit grant; with no commit grant, say it is uncommitted
   and ask). Owner agreement with the proposals is agreement in principle only: propose a brainstorm and vet (optionally a separate session) before any spec,
   and keep the in-flight build's scope unchanged.
2. Any plan the controller wrote itself (any rock count), or a multi-rock contract set, with no
   rocket-fuel vet record gets a read-only vet before execution methods are offered: by a model other
   than the one that wrote the plan (the owner's recorded choice of vetter applies when there is one). It checks every finding and change
   against the code and returns READY / READY WITH AMENDMENTS / NOT READY plus a rock grouping; state
   verdict and vetter in the message that offers the build. Quick-fix-lane and single contract-only rocks
   rely on their per-rock reviewer. Amendments the controller applies after NOT READY, or after Critical
   or Important findings, are unreviewed controller work: label the plan "amendments applied, re-vet
   pending", never "ready" or "vetted", and send it back to the same vetter for a round-2 check that each
   finding is resolved in substance and nothing new was introduced. Only a round-2 READY, or READY WITH
   AMENDMENTS with Minors only, counts as vetted; if round-2 amendments are again controller-applied, say
   so in the status line and name the later review that covers them. Before accepting a reviewer change
   that alters a function's preconditions or failure mode, grep every caller and check its state at the
   call site (test the real caller order when the failure is swallowed by design). Two consecutive NOT
   READY rounds hinging on runtime or platform behaviour end paper vetting: run the cheapest real probe
   (6), re-plan from it, cap paper rounds at three, and send remaining amendments to per-rock review with
   an explicit status line. A vet stopped by that cap does not satisfy a reviewer-gated build grant;
   moving its remaining amendments to per-rock review needs owner approval. When two consecutive vet
   rounds find new holes in the same retry or dedup shortcut, ask what it saves against what it risks;
   one that trades a visible, harmless outcome (a duplicate) for a silent-loss risk is proposed for
   removal before another round. When round 2 reports a new finding of the same class (ordering, race,
   re-entrancy) as round 1, stop patching: replace the state model with the simplest one that makes the
   class impossible (one newest-wins slot drained by one resolver, re-read after every await), then re-vet.
3. Every rock has a runnable proof command. If the plan's proof commands are wrong for this repo (a named
   test runner that isn't installed, arguments that do not match a cited script's usage line, a layout
   assertion that cannot hold at a listed viewport), resolve it now and say so — a proof you cannot run is not a proof.
   Run it with the project's own interpreter (repo venv) and check the baseline count. For a compiled
   app, grep the repo's ledgers, plans and evidence for the last passing test command and adopt it
   verbatim (flags such as ARCHS=arm64 ONLY_ACTIVE_ARCH=YES, destination by id, its own derived-data
   path, apart from build outputs); record it as the rock's PROOF line, and the baseline as count +
   simulator id + runtime version. A clean baseline that fails is rerun on a second runtime before it
   counts as a regression; an environment-only red goes in the ledger. For compiled rocks
   other than Swift/Xcode (see Invocation), run one `cargo test`-style proof inside the builder's sandbox
   before rock 1, controller-directed; if it fails, the contract's PROOF reads "the controller runs it;
   do not run it; report DONE with the diff and the tests you added".
4. When Codex is in the crew, `codex --version` succeeds. Broken install: report it with the remediation command (`npm i -g @openai/codex@latest`) for the user's approval; do not run it.
   Auth errors: the user runs `codex login`.
5. The working tree is clean, so the build diff is exactly the builder's work.
   Uncommitted work that is not this run's own artifacts: stop and ask. Also
   list peer sessions on the repo and record their file footprint in the ledger.
   Build worktrees live outside cloud-synced folders (iCloud Documents evicts files mid-build);
   before each long build or proof run `ls -lOR <dir> | grep -c dataless`, and
   treat a hanging read as an eviction signal, not a code bug.
6. Every endpoint the plan names (local or remote) has its request and reply
   shape recorded from a real probe — a `curl` or an existing working client —
   not from memory of similar APIs. A plan that asserts a transport shape
   without a pasted observation gets one probe from you before rock 1; a wrong
   shape passes every injected-double test and surfaces only at the live gate,
   after every rock has encoded it. A new endpoint's probe also records response
   bytes at the intended page size against every cap. The same applies to any
   plan or reviewer claim about how an external service or platform behaves
   that would remove or limit a feature the owner asked for: run the cheapest
   real probe (a small script against one or two real URLs the owner supplied),
   record the measurement in the ledger, and rule on it, not on the assertion.
   A "tool X cannot do Y" claim carried from an earlier spec or note (no Duo
   simulator) is re-probed live once per toolchain version.
   No probe possible → mark the ruling provisional and add a live probe step to
   the build. A shipped ruling later proven wrong is said plainly, logged, and
   reversed in the next build. Before speccing a deferred roadmap item, check
   each noun in its size estimate (target, contract, UI) against the code
   read-only and restate the size first; a research claim that a capability
   "already works" must trace both its write and read paths or cite one
   behaviour test before it reaches the owner.
7. Verification uses harness-native tooling. If proving a rock seems to need a
   custom bridge, escalated permissions, or a sandbox workaround, the fix is a
   different mechanism (accessibility tree, a screenshot tool that already
   works, human eyes on a small artifact), not more privilege. Acceptance
   criteria constrain outcomes, rarely mechanisms.
8. A UI or asset ruling the controller authored alone is unreviewed design and does not reach a go
   gate. Before offering a go on any visual or interaction ruling (fold cue, marker glyph, indent,
   colour, icon set) or an asset rock, run a design consult and say so: one reviewer briefed on the
   installed design skills (impeccable, ui-ux-pro-max) and the project's design doc if one exists,
   given the screenshots, the diagnosis and the proposed fix. Fold its agree / amend / replace verdict
   into the contract, list what it cut or added, and record the consult as a ruling; an asset contract
   names the consulted skill and any harness-native fallback. Every UI rock's contract and ledger entry carries a design-consult line: the design skills the builder brief cites, the ones the design reviewer loaded, and the ones ruled out with the reason (hallmark is web-only). An approved mockup is the consult's reference, not a waiver; dispatch the design reviewer beside the code reviewer, on screenshots of the built screens. Before mocking from a reference recording or app, write a placement table from its frames (each control, its edge or corner, whether it moves between states), put it in the mockup note and check the mockup against it; the panel's side and its toggle's side are separate facts. List the postures and sizes in scope and confirm a reference frame for each; ask the owner for missing ones before recommending, and pass the frames to the reviewer. For a control with a "stays put" rule, compare the state mockups side by side: its parent container is visible and its coordinates are the same in every state. Before asking the owner to choose a UI
   scope (e.g. view-only versus interactive), render each option as a mockup on the owner's real data,
   stacked in one visual with the recommended one labelled and one line of cost and risk each; never
   ask a UI scope choice with text labels alone. For a native app, capture each option as a real simulator screenshot, send the frames as files, then ask a plain question naming the options; the owner cannot see AskUserQuestion previews. When a UI rock adds or grows a horizontally scrolling
   row whose item count comes from data the owner controls, the consult and the device proof count
   the items the row will hold with the owner's real data against how many fit at the owner's device
   width; more than about twice the visible count off screen is a finding raised before acceptance
   (`references/proof-and-release.md`, Render and screenshot proof).
   For a chart, the consult computes the plotted series on the project fixture or the owner's real data and states its range and its number of distinct values: a series with one or two distinct values (a running average is flat by design) is a finding before go. It also asks whether the chart needs selection or scrubbing to read exact values.

## The three seats

| Seat | Does | Never does |
|---|---|---|
| Builder (Codex) | writes code and tests, runs the proof (not on Swift/Xcode rocks), reports | commits; dispatches its own reviewer |
| Reviewer (subagent) | reads the diff against the task brief, reports findings | edits code; re-runs tests the builder ran |
| Controller (you) | rock grouping, rulings, **runs the proof**, adjudicates, commits | writes implementation code; trusts a pasted proof |

The seats exist because they fail differently. The builder cannot see its own
blind spots. The reviewer may run short read-only measurements under the Review rules below; it does not duplicate the builder's test run. You can execute, and you hold
the cross-rock context neither of them has.

## Rock grouping

A rock is the smallest unit worth its own build call and its own review. Group
plan tasks into a rock when they share a layer and a test file; split when a
reviewer could sensibly approve one and reject its neighbor. When an owner's answer adds a dependency (a field whose feature does not exist yet), move every field that needs it into the rock that builds the dependency, so each rock ships only working controls; say so in one line and log the split as a ruling. Three to five rocks
suits most plans. Store-layer tasks group well; a UI task that changes shared
templates usually stands alone because later rocks build on its shape. Rocks run
in parallel only on disjoint file lists written to the ledger first; tell each
builder which files the concurrent rock owns, and attribute every red in a
shared-tree proof to a rock by file before calling it a failure or a flake. Keep
Codex rocks within about three tasks and 600 diff lines.

Before the first build, scan the plan for conflicts and write the result as a
table in the ledger: one row per pair of tasks sharing a file or interface
(what one produces against what the other consumes), one row per task for
internal self-agreement. Rule on every conflict found, record the ruling, then
start. "The scan was clean" without those rows is not a scan.

Include directed prerequisite/interface dependencies and planned shared-path
writes in that scan; reject missing or cyclic prerequisites. Bind acceptance to
source identities and renew affected transitive acceptance after relevant changes
as detailed in `references/contract-and-scan.md`. Existing parallel eligibility
still applies; a consumer cannot use acceptance of a changing prerequisite.

Two more rows the scan must carry, because task-scoped reviews never see them:

- **One row per binding spec constraint** (timezone, clock source, process
  model, privacy clause, "never fetch"), mapping it to the task and the test
  that proves it. A constraint with no proving test is a finding before rock 1.
  Tests that vary the deployment environment (`TZ=UTC` for a Pi that defaults
  to it) belong here; a suite that only passes on the author's laptop has
  proved the laptop.
- **One row per new test file naming the existing test it mirrors.** Vet
  fixtures by precedent: copy the layout from the nearest existing test of the same function rather
  than re-deriving the callee's preconditions from its signature. Signature checks prove a call
  compiles; only the nearest existing test proves the call's environment (directory layout, guard
  roots, parent creation) is right.
- **Further rows** (details in the reference): environment-sensitive tests,
  literal-test fixture values vs callee preconditions, parser fixtures captured
  from real input, runtime semantics deferred to "verify live" (probe a
  disposable fixture first), "does a new layout inherit a narrow-container
  precedent?", and new test files grepped for name clashes and compiled on a
  scratch copy.

Before writing the first contract or the conflict scan, read
`references/contract-and-scan.md`.

## The build contract

Write it to a file and feed it on stdin. Before writing any contract, read
`references/contract-and-scan.md`, The build contract: the field list, the
cross-layer field rule, `BLOCKED` handling and the pre-dispatch refresh.

## Invocation

Codex mechanics live in `rocket-fuel`'s CODEX-INTEGRATOR reference — read it
rather than improvising flags, which have changed across minor versions. The
essentials that bite: prompt on stdin from a file, `2>/dev/null`, capture the
JSONL stream to a file and parse after exit, `--json -o <outfile>`,
`--skip-git-repo-check`, fresh filenames per round, and resume by explicit
thread id with the sandbox mode and authorized writable_roots passed explicitly on
every `codex exec resume` (CODEX-INTEGRATOR). Swift/Xcode rocks are the stated
exception to builder proof: code-only for the builder (no SwiftPM or xcodebuild;
the nested sandbox fails; no preflight) and the controller runs every proof, SwiftPM with `--scratch-path`
outside iCloud. For every compiled rock the controller diffs the normalised
warning set against one captured at the Preconditions 3 baseline run; a new
"nearly matches" or "does not satisfy" warning on a protocol or delegate member
is a blocking failure (the mismatch compiles, tests pass and the callback never
fires). Ten-minute cap on every call. When a call leaves no `-o` file, read
the stream head for `turn.failed` / usage limit before anything else; a refused
or quota-failed Codex call switches to the fallback builder (a Sonnet subagent
under the same written contract, reviewer and controller proof unchanged),
never a retry. Record the switch as a ledger ruling and note the quota reset
time in the owner's standing notes file so later sessions skip
the probe. The
failure table and the `< /dev/null` plus approval-preamble rule for one-shot
calls are in `references/contract-and-scan.md`.

**On timeout, verify before retrying.** A killed build call has usually already
written its files; only the report died. Check the tree, run the proof, and if
it is green treat the diff as the report. The thread id is still in the stream
file, so fix rounds can resume normally. Retrying blind discards finished work.
Whenever a run is killed or superseded, stop every background task waiting on
it (TaskStop by id) and say so in one line; before reporting a step, rock or
session done, list running background tasks and stop every one that no longer
serves an open step, saying so in one line.

**Background runs are capped and narrated.** Start every background proof
and every mutation run (a mutation can leave a lock held and hang the runner)
with a hard per-run time cap (e.g. 300 s per xcodebuild test) that kills your own
hung run and records it. Every dispatch message and every turn that ends while a job
runs carries one line: what is running, its expected duration (from the last
measured run), and the next step. Never send a bare "running". At each
completion, give a one-line status with
the remaining steps and a time estimate to the next owner gate. Check the
elapsed time of each running task whenever reporting progress, and report a
stall the moment a run exceeds its expected duration, with the evidence,
instead of waiting for the owner to ask. Never kill, shut down or restart
processes or services the run did not start (verify-change cleanup; no pkill or
killall on simctl or CoreSimulator); pass the device reserved for the run on
every simulator call; when a shared
service hangs, report the proof as blocked.

**A stopped subagent is resumable — check before replacing it.** When a
dispatched agent stops, is interrupted, or its completion notice says no result
was recorded, check whether it can be resumed with SendMessage and say which you
are doing and why. A stopped agent keeps its transcript, so resuming preserves
everything it already read. Spawn fresh only when resumption is refused, or when
the brief has changed enough that its existing context is a liability rather than
an asset — and then say what changed. Never spawn a replacement silently while
the original is resumable.

## Review

Hand the reviewer three paths — the task brief, the builder's report, and a
diff file you generated — plus the binding constraints copied verbatim. Tell it
the tests already passed and not to re-run them. Never pre-judge a finding for
it ("don't flag X"); let it raise the finding and adjudicate yourself.

**The diff is the report.** The reviewer diffs against the plan text itself,
always, whether or not a builder report exists. The builder's report is useful
for its deviation list, never as evidence of fidelity — a "verbatim" claim is a
claim. This is also why a builder that dies mid-proof costs nothing: the
pipeline never depended on its say-so.

**Grant read-only execution and ask for numbers.** The brief says: "You MAY run
short read-only snippets to verify a claim empirically — encouraged; measure
rather than reason where you can. No network, no writes, copies of real data
rather than real data." A reviewer restricted to reading produces opinions; one
permitted to measure produces evidence. A finding backed by a measurement
states the measurement: "67.3 seconds at 32k tags" is actionable; "this regex
may backtrack" is a conversation.

**Scale the reviewer to the consequence, never to how much code was
pre-written.** Untrusted input, persistence, money, deletion, network, and
migrations earn the most capable reviewer available. Literal code in the plan
does not lower risk; it relocates it from the builder to the plan author, who
wrote it without a compiler, without tests, and with the least runtime context.
The plan is the controller's unreviewed work: a rock that transcribes it
faithfully has been checked by nobody. Task reviewers keep flagging plan-mandated defects at
full severity; "the plan said so" is a ruling for you, not a downgrade for them.

**A guard over production data is reviewed against the data, not the guard.**
When the rock's diff touches a guard, filter, or branch protecting real user records from a
destructive or duplicating operation, the reviewer brief must instruct a READ-ONLY query of the real
data store: enumerate every value the guarded column actually holds, and report the counts. Reasoning
from the guard's source proves the branch is written correctly, not that it covers the values that
exist. State that the query must not mutate, and require the enumerated counts in the report, so you
adjudicate against evidence rather than a claim.

Extend the brief by the change: a pattern edit over a real file gets a read-only
match count; a concurrency-model change gets a whole-codebase read-then-write and
I/O-in-transaction sweep with measurements; a schema-invariant change gets an
exhaustive before/after enumeration and a real-records pass; a new or newly visible UI control
gets one live click; "unchanged layer" claims get verified. Wording is in
`references/contract-and-scan.md`.

## The controller's split

Always yours, never delegated: running the proof command, adjudicating findings
and recording rulings, cross-rock coherence, and the diff stat plus any file
spanning task boundaries. The full-diff read is conditional. Before the first
review, read `references/contract-and-scan.md`, The controller's split.

## Fix rounds

Findings that are Critical or Important enter the loop; Minors go to the ledger
for the final triage, except a Minor that loses or corrupts stored data on a
normal path, which enters the loop whatever its label. After fixing a defect
class, tell the next dispatch to check sibling modules for the same class.
Resume the same builder session with the findings stated verbatim, one
consolidated message per round, and require the covering tests plus their output
in the fix report, each new test seen failing against the bug before the fix (a
test that passes with the fix disabled proves nothing). Set the round limit
during preflight (normally two to three,
within the task budget). At the limit, checkpoint the unresolved proof and stop
implementation; diagnose within the existing grant or propose a re-scope. More
implementation requires an approved budget/scope extension, never a silent reset
or a controller implementation takeover. Ask for that extension in plain words,
starting with what the remaining bug would do to the owner
(`references/proof-and-release.md`, Owner-facing messages).

Charge a defect to the rock whose change introduced it; before dispatching a fix, read
`references/contract-and-scan.md`, Charging a defect to a rock and Fix briefs.

**A fix to ordering code is new code.** When a finding's fix touches request
ordering, queues, sync/abort, swaps, locks, or retries, send the fix itself
back through review, and prove it with a run that injects delay into the window
the fix claims to close (slow the request or response, act during it, confirm
every action lands). String checks or ordinary unit tests alone do not prove the runtime ordering.
Resolve or explicitly adjudicate every Critical or Important finding; zero
Critical labels alone is not completion. Exercise delayed and out-of-order
responses where relevant. Text-only or styling-only fixes need no extra round
unless behavior or material uncertainty changes. Pure-logic fixes still need
their covering proof and review when risk or unresolved findings warrant it.

A finding that contradicts the plan's own text is yours to rule on. The spec is
the binding authority, the plan is its argument. Record the ruling either way;
never silently drop a finding.

When a vet or review round forces a design change after the owner approved the
spec and the owner is asked to choose, the same message says how the approved
plan changes (`references/proof-and-release.md`, Owner-facing messages). Do not
make the owner ask whether the original plan changed.

## Ledger

One file per plan at `docs/superpowers/ledgers/<plan basename>.md` in the
project repo, created during preconditions before rock 1 and updated before
presenting for approval. Before creating or appending to it, read
`references/contract-and-scan.md`, Ledger. After a context compaction, trust
the ledger and `git log` over memory.

## Commits

Before the first commit and before close-out, read
`references/proof-and-release.md`: it holds the hook, worktree, merge-base and
staging rules.

Name the authorized delivery endpoint before acting: verified change, branch
commit, PR/merge-ready, merge, or deploy/restart. Carry prior grants forward,
but one endpoint does not authorize the next. A change started from an owner's answer to
a design question is a new rock with its own delivery endpoint: state the endpoint and ask
for the deploy go in the same message that reports it built, before taking any shared lock. When the owner names an endpoint
the project lacks (commit on a non-git tree), state the mapping in one line
(verified-artifact identity: cumulative diff plus checksums) and record it as
a ruling first. Inspect commit hooks and restart
effects first. If the normal action has an excluded side effect, first check for an existing project-approved path that avoids it while preserving required checks. Use that path only within the existing grant; otherwise report the specific blocker. Do not disable hooks or protections by inference. Bind accepted proof/review to the current head/base or scoped
diff/content identity and tested environment; relevant changes require fresh
affected proof. Unknown or conflicting readiness cannot pass a release gate.

When commits are authorized, make one per rock after its review is clean, naming the rock
and what the review changed. The builder never commits. Whether commits land on
main or a branch is the project's convention, not this skill's — check, and
record it as a ruling.

**Stage by path for the whole run.** Never `git add -A`, `git add .`, or
`commit -a` while a builder can write into the same tree: a broad stage
silently annexes its uncommitted, unreviewed output. Check `git log` before
telling the user what is or isn't committed. Before every controller commit, run `git status --porcelain` and confirm
each staged path is your own artifact. A file holding a peer session's hunks is
staged by filtered hunk, and the staged diff is grepped for zero peer strings.
Worktrees share hooks: write a `hooks:` ledger line before the first commit. A
fast-forward merge fires no post-commit hook, so verify the deploy ran. If the base
moved, merge it in, check overlaps and re-prove before release.

**A release step blocked by another session's uncommitted edits is coordinated,
not only reported.** When a merge, commit or restart is blocked because those
edits sit in files the release touches, identify the owning session
(ListAgents, the project record, closeout ledgers, file mtimes vs process
start) and message it if it is live. If no live session owns the edits, say so
with evidence and propose the safest path that leaves them untouched
(index-only staging of own changes, proof the peer diff is byte-identical
before and after, and whether the running service already loads the peer
code). Ask once for the remaining permission and finish.

**Gates consume the real exit code, in a separate call.** Never gate a commit
on a piped proof — a pipe's exit status belongs to its last stage (`tail`,
`grep`), not the test runner.
Redirect the proof to a file and branch on the runner's own status, or read the
proof result in one tool call and issue the commit in the next. A check and the
action it guards in the same batch is observation, not control — the action
runs whether or not the check passed.

## Close-out

Pre-flight: re-read the standing CONSTRAINTS block and confirm every contract in
the run carried it.

Before presenting release gates, run the whole-branch review (cross-rock
coherence, the record-lifecycle check on any dedup rule, end-to-end flows, release safety under the live config, and any
skill or config text the release adds; fix code no reviewer re-read is read first) and state its verdict; controller-authored
text going into a gate is reviewed in that pass. Never present a gate while a
required review is outstanding; if one is skipped, say so in the gate message.

**Gate messages.** Before any message that asks the owner to approve or choose,
read `references/proof-and-release.md`, Owner-facing messages. When several
owner gates are pending, first dispatch one fresh read-only reviewer (most
capable model) to vet every gate against the real files, and present each gate
with its verdict and evidence. After any review that returned minors, list
every minor as fixed or deferred and offer "fix the minors first, then ship"
beside "ship as is" before any commit or upload starts. Ask every gate in plain
words: what is finished, where it sits now, and what each choice changes for
the owner.

Before close-out, read `references/proof-and-release.md`. Proof and release rules: read a rendered desktop and phone
screenshot per new layout and an empty-state screenshot of each new page or panel beside the populated one before reporting
ready or released; a builder's "untested in a browser" is a mandatory render-and-measure, with overflow and decoration boxes
measured in a real browser; proof copies disable outbound integrations; the final full-suite proof runs with no scratch
server or browser alive; the proof also runs the test modules that import every changed file (shared functions' callers
included) and, on a no-git tree, a whole-tree diff against the pre-build snapshot. If the agent is blocked from a live or
persistence step, hand the owner one idempotent script with STOP gates plus the full allow-rule set, then verify; a remote
owner gets all reversible prep done and one yes/no naming the irreversible part. Whenever work is ready for the owner to look
at, hand over a curl-tested tailnet URL (host and paths live in the project record; `tailscale serve --bg --https=<port>` for
a localhost-only server, confirm once, turn it off after). Immediately before naming an app build number in the gate
question, re-read `git log -1 main` in the app repo, list the sessions touching that repo and take max+1 across all
evidence; a max+1 computed earlier in the session does not count, and a peer session that holds or is about to cut a build
gets one coordination message, named in the gate. A consuming bulk op keeps a copy of its input until verified. The live
checkout is production: follow-ups go through the release path.

**Owner steps (a device trial, an acceptance check, a manual file action).** Read `references/proof-and-release.md`,
Owner-run path, the Owner-run trials and manual steps block, before sending any, at whatever point in the run that is. Read the current device, vault
and record state read-only first and adjust the steps when it shows the owner already did one, with the evidence. Give the
steps inline in the chat message, one block at a time, naming the app or surface and the exact item for every action; run
Mac-side shell checks yourself. At trial close-out, list every artifact the trial left in real data as a "Trial residue"
item at the top of the next steps; the trial is not reported as closed while residue is unlisted.

Report the commit range, or the verified uncommitted artifact when commits were
not authorized, both proof results, every ruling you made with what it
costs if wrong, and the deferred minors. If the repo keeps a `CHANGELOG.md`,
the release that lands the work adds its dated entry in the same change; never
create a changelog where the project has none. The rulings list is the only place
decisions you took on the user's behalf reach them.

Before reporting the run done, check the result against `criteria.md` in this folder.

## Red flags

| Thought | Reality |
|---|---|
| "The builder's proof output looks fine" | Run it yourself. This is the one non-delegable step. |
| "I'll read the whole diff to be safe" | The reviewer already did. Read what it flagged. |
| "Timeout — retry the build" | Check the tree first; the files are probably written. |
| "The reviewer is wrong, I'll drop it" | Adjudicate and record. Silent discards are forbidden. |
| "I'll just fix this one myself" | Controller fixes skip review and pollute your context. |
| "Skip the review, the fix was small" | Unreviewed fixes are how regressions land. |
| "The plan has the literal code, cheap review" | The plan is your unreviewed work. Scale to consequence. |
| "`git add -A` for my ledger commit" | The builder's tree is in there. Stage by path. |
| "Proof printed OK, chain the commit" | A pipe's exit code is the formatter's. Read, then act. |
| "Small diff, I'll build it myself" | Contract exists → Codex rock, reviewer unchanged. |
| "READY WITH AMENDMENTS (applied)" | Controller amendments are unvetted. Re-vet before "ready". |
