---
name: verify-change
description: Prove a code change works by using the real app, from isolated worktree to live deploy, with evidence at every step. Use when making, fixing, or shipping any change in a project that has a verify-<project> adapter skill, before saying a change is done, and when asked to "verify", "prove it", or "ship and check". Also use to build a new project's adapter from the five questions.
---

# Verify a change

A change is done when the running app shows it working, a check proved it could
fail, and the evidence is in front of the user. Tests passing, or the code
looking right, is not done. (`superpowers:verification-before-completion` is the
mindset; this is the procedure.)

This core is generic. Every project-specific value — paths, ports, commands,
deploy mechanics, gotchas — lives in the project's adapter skill,
`verify-<project>`. Read the adapter before the first code edit, not at the commit gate (its
Isolate step decides where edits happen). When it exists, run its own CLI
(`start`, `gate`, `deployed`, `cleanup`) instead of a hand-built runner, and
switch over mid-run if it appears late; after a build pipeline, the pipeline's
worktree and current-diff gate stand (below). Where the adapter fails (say, a
fresh worktree lacks an untracked config), record the gap and the workaround as
an adapter finding; never silently replace it. If the project has none, build
one (see "New project" below) before verifying anything; the user invoking
`verify-change` for that project counts as asking for the adapter. If the user
did not invoke verify-change and a rule forbids building an adapter unasked,
say so and run the checklist by hand.

**After a build pipeline** (RF-SDD, subagent-driven development): verify in the
worktree the builder used — do not create a second one — and reuse the
pipeline's gate and review when they ran on the current diff (same tree or
commit). verify-change still owns Launch, Prove, Prove-can-fail, Land and Record.

## The checklist

Run in order. Do not skip a step; if one is impossible, say which and why.

1. **Isolate.** Work in a fresh worktree/branch via the adapter's `start`
   (or the pipeline's worktree, above). Never edit the main checkout. Before the first write of an approved build,
   list worktrees, branches and recent uncommitted edits touching the same
   files; if another session is already building it, stop and offer
   verify-instead. Wait on that session by watching its worktree for quiet plus
   no test process, not by idle notices from same-named sessions. Prefer a
   worktree outside cloud-synced folders (iCloud, Dropbox): fast rewrites there
   spawn conflict copies such as `app 2.py`. On a device, when isolation is
   asked for or a test build could replace the owner's installed app or reach
   its data, build a separately named app with its own bundle id. Before
   installing, check its entitlements, app groups, keychain and URL sharing and
   that it writes to a synthetic destination. Never open the owner app's
   container or real vault to prove a synthetic test (a copied dataset is fine;
   the owner app's live container is not); tie device evidence to the separate
   app and report any isolation limit left. Before any device readback or
   install, at any step, record the target bundle id's installed version,
   executable path and install time, compare them with the expected build and
   list the sessions that could hold the device; stop and ask on a mismatch,
   and label each copy with the build observed at copy time. To compare against
   an older build, install it on a second simulator, never over the current
   one (a build without the App Group drops the shared container and the
   proof data).
2. **Launch + Doctor.** First re-check the skill list for `verify-<project>`;
   it can appear mid-session. When the change spans a second project, read its
   recorded gotchas before the first build or launch there, and run the
   real changed server branch, not a stub, when the client under test talks to
   a server changed in the same task. Start the app via the adapter. Doctor is read-only:
   app answers, right branch served, no console errors on load. Prove the
   page runs the changed code: fetch one changed source file from the running
   server and find a new identifier in it (a worktree preview can serve the
   main checkout; if so, start a worktree-scoped launch config), and for a
   CSS change read the changed element's computed style or the stylesheet
   text the page itself loaded (the browser pane's service worker can serve
   an old stylesheet while curl returns the new one; if so, retry via the
   other host form, 127.0.0.1 or localhost, and say which was used). A stale
   or wrong build here invalidates every later step. If the port is taken,
   find the holder (its process cwd); never kill another session's server.
   Run the Gate while you wait, and let step 7's toggle supply the "before"
   evidence if reproduction has to wait. Code that loads only at startup
   (server code, filters, config) needs a restart of the scratch server after
   each change; templates and CSS may reload live — don't mistake the mix for a bug.
   A fresh dev server's file watcher can reload the page for 30–60 s: after
   preview_start, wait until preview_logs shows no new "page reload" lines for
   about 10 s before driving the page, re-read the tab ID from the preview_start
   result every time, and read console errors only after a fresh load.
   - Device and simulator waits (boot, install, launch, screenshot, first
     load), at any step: post one line before any wait likely to pass a minute
     (what is running, what will be checked), wrap every `simctl` call in
     `timeout`, and say at once when a step times out and which recovery is
     being tried. After two hangs, stop retrying; report what is and is not
     verified and ask whether to continue on a real device. Never leave the
     owner without an update while waiting on a background task or a hung tool.
     A blank screen shortly after launch is not yet a hang: wait, take a second
     screenshot, log CPU for about 10 s and read `uptime` (a busy Mac makes
     debug launches take several seconds). Report "blank at N seconds, not yet
     diagnosed", and ask the owner for a fix round only after two observations
     separated in time.
3. **Reproduce first.** For a bug, see it fail in the running app before
   editing. For a feature, see it absent. Keep this "before" evidence.
   - List each reported symptom separately. One is fixed only when it was seen
     failing and then passing in the kind of environment the user saw it in
     (device posture, home-screen app vs browser). Any other is reported as
     untested, gets no speculative code in the same change, and its next step
     is a measurement on the device (viewport, visualViewport, safe-area
     insets, media-query state, recent resize/orientation events). For a device feature that depends on
     synced or migrated state (keychain, cloud sync), first read the one
     on-device indicator of that state (a Settings line, a file) before
     theorising about code; an earlier "sync unverified" item is the first
     suspect. If the device state cannot be read, before archiving or
     uploading a build that rests on an inferred cause, list the cheapest
     owner-run step that splits the hypotheses (iCloud-backed app: open the
     folder in the Files app, note cloud icons, reopen the app) and its
     possible outcomes.
   - A loose word for a surface ("card", "page", "list"): grep the shipped
     templates for it as UI copy or a view name and list every surface it could
     mean. Check the one whose own label matches first; if two still fit, check
     both in the same pass and report each by its on-screen name.
   - A motion bug with a recording: extract the moving region at native or
     30 fps (ffmpeg crop + tile) across each transition and report per-frame
     numbers (frames still, frames the move takes, any post-settle nudge)
     before calling the motion normal or asking which motion is meant. Low-fps
     contact sheets only locate transitions, never clear them.
   - A finding about the owner's live data: select the records by id or exact
     title, never a loose pattern, print id and full title for every row
     counted, and check it against what the owner sees (run the same search the
     app runs, or ask). If the rows are different items, retract plainly and
     propose no repair. Never propose a write to live data from a query whose
     rows were not individually identified.
4. **Change.** Smallest complete change. Send the edit alone and read its
   result before starting the build, test or screenshot that verifies it (a
   refused edit must stop the proof, not run beside it); the proof prints a
   marker from the changed source (grep the new line) so a stale build cannot
   pass. When it replaces an existing feature
   or control, first read the old one end to end and list every purpose it
   served; carry each into the replacement, or name each dropped one in the
   report and ask before shipping. When it adds a control to one of several
   pages that show the same content (a family roll-up page and each person's
   own page), first read the navigation template to learn which URL the owner
   reaches from their own pages, and put the control there (or on every page
   they use).
5. **Gate.** Build and tests via the adapter's `gate`; with no adapter, first
   grep the newest evidence and ledgers for the last passing gate command and
   reuse its flags verbatim (record it in one place). Use the real exit code,
   never a piped or tail'd one. A passing suite with a non-zero exit is
   unexplained, not green: find the cause and rerun. Wrap every background
   gate (full suite, archive) in a hard timeout (e.g. `timeout 2400`) and,
   before ending a turn on it, check that its log is growing and, for a test
   suite, tests have started (count `Test Case` lines, or the runner's own
   per-test lines). If the log has not grown for about 5 minutes, or no test
   started after the build finished, treat it as hung: stop it, for a
   simulator suite reboot the simulator (`simctl shutdown`/`boot`,
   `bootstatus -b`), run a one-class smoke test to prove test launch works,
   then rerun; a second hang ends retries per step 2. Report a hang as a
   hang, never as "still running". Never edit a script while
   one of its commands may be running (bash reads scripts as it goes); write a
   new file and move it into place. After a test-file edit, trust a red UI-test
   result only if the step trace shows a query or string unique to the new
   code (`test-without-building`, or a reused derived-data path, can run the
   previous test binary); if it is missing, uninstall the test runner from the
   simulator (`xcrun simctl uninstall <udid> <runner-bundle-id>`, never the
   owner's app) and rerun on fresh derived data before blaming the fix.
   Uninstall the runner before every decisive proof and mutant run.
6. **Prove.** Drive the real user path at each adapter viewport. Capture the
   action and the resulting state (snapshot/text, plus screenshot showing app
   identity). Check side effects (stored data, network), not only pixels.
   Under viewport emulation, click by in-page query (text or aria-label), not
   a pixel or ref; a click that changes nothing and logs no error is retried
   once as a DOM `element.click()` before the app is debugged, and the report
   says the tap was scripted, not a real touch. Likewise a bulk `type` into
   inputs that move focus per keystroke (one-letter cells) can fill only the
   first; before calling it an app bug, repeat with per-key presses or
   Playwright `keyboard.type` with a small delay.
   For layout changes, drive every state the template can render (open,
   done/undo, editing, selecting, prompts), not only the state in the report:
   list each row type and state the diff touches (one per changed view branch)
   and seed each through the real UI with invented data (an empty section is an
   unverified branch, not a pass), then move one item from one state to
   another and re-check every screen that shows it;
   a scripted sweep over pages × viewports beats one screenshot, but only after a
   preflight in the same run: the page carries the target app's identity marker
   (title or a known element), the device media query under test matches in that
   context (matchMedia result plus a layout-specific element), and the sweep
   reproduces the owner's reported defect on the page they reported it (with a
   threshold small enough to catch it). Without that positive control a clean
   result on the other pages proves nothing. After a
   spacing or layout fix to a control with more than one state (closed/opened,
   collapsed/expanded, a button that unfolds into a form), screenshot each
   state at phone width (click to open, then closed again) and confirm the
   same spacing applies to all of them; one state's screenshot is not
   proof. Unexpected
   state found here: reproduce it on main or live before blaming the change —
   pre-existing issues become follow-ups.
   - Scroll-snap, momentum or frame-timed behaviour: first prove the chosen
     browser delivers scroll events (one scripted scroll, one listener
     count); if not, go straight to headless Chromium and WebKit with
     synthetic touch events (desktop WebKit has no Touch constructor, so
     dispatch a plain Event with `touches` defined). Restart the dev server
     after any branch switch before measuring.
   - Open the changed page by clicking through the owner's real nav, not by
     typing the URL the spec names, and confirm a new control is visible
     without scrolling past long content; if it sits below the fold, add a
     visible entry point near the top.
   - A change asked for across a whole dashboard or every page: inventory all
     routes and put each in an acceptance matrix covering the requested theme,
     layout and interactions. A shared theme is not completed responsive
     composition. Before claiming every page is complete, visually verify each
     route and name any excluded or unfinished page; never silently leave a
     secondary page on the old layout.
   - Before calling a UI responsive or fit for phone and desktop: at
     representative phone, laptop and wide-desktop widths, with representative
     populated content, inspect the rendered hierarchy, panel balance, readable
     line lengths, action reachability, empty states and scrolling distance,
     not only overflow. Screen-width adaptation is separate from an explicit
     distance-viewed TV mode; do not infer TV use from resolution. Report what
     was visually verified; no universal fit claim from a few geometry
     assertions.
   - A named UI option or mode approved from a visual prototype: exercise each
     implemented option in the live UI and compare it directly with the
     approved prototype, screenshot or reference. Record the option's defining
     visual properties (card size, image placement, ordering, interaction) and
     verify those, not only that its CSS class or control exists. If the
     container works but a defining treatment was lost, report the mismatch and
     do not approve the design.
   - Tap every link or tap target the change adds and confirm the destination
     shows what the label promises (same filter, same count), not only that it
     opens. If the destination's filter differs from the source's, flag it
     before calling the change done. When a change hands a URL, intent or file
     to the OS or another app, drive that hand-off once in the real runtime and
     record where it landed (front app, server request log), not only the
     value passed. A change that hides, removes or moves a destination: drive
     every entry that can select it (links, menu commands, notification open
     and action buttons, restored state; app running and not running), not only
     taps. A plan line that pins an API form (async vs completion handler,
     actor isolation) is a claim until each system entry point has been driven
     once. For notifications, read the simulator's pending and delivered
     plists (ids only) and use `simctl push` with the app's category and link
     to prove the cold tap path.
   - A screen that shows data another process wrote (an extension reading an
     App Group file the main app writes): before calling a fix proven or
     broken, check who wrote it and when. Run `codesign -d --entitlements -` on
     the simulator build for application-groups and read the file's timestamp.
     If it is stale, test the mapping logic directly on a real error and label
     the screenshot as stale input.
   - A contract that promises a visible message (a "N could not be moved"
     notice, an error line): drive the one path that should show it and make
     the message appear once; passing builds, tests and review do not prove it
     can show.
   - In a touch-first app, list every indicator whose detail is reachable only
     by hover or title, and confirm the same detail shows in a tap-reachable
     view at the touch viewport. If not, it is a bug: fix or report it.
   - Time-limited UI (undo toast, snackbar, timed window) must be checked inside
     its own window: send the triggering action, the screenshot and the follow-up
     tap in one batch with no reasoning between them, or launch a DEBUG build whose
     argument lengthens the timer. Screenshot after every sheet presentation before
     tapping into it (the same for a popover or menu); a tap sent during the present animation is dropped or lands on the control sliding under it and silently changes data. When a later screen shows unexpected data, check the preceding taps for a mid-animation hit before suspecting the app.
   - Simulator input: when taps do not flip a SwiftUI Toggle, drag a short
     `touch_path` across the switch before suspecting the app. After any
     swipe, take a fresh screenshot before computing tap coordinates, and swipe
     slowly (about 1 s) to avoid momentum. End a drag with a short final hold
     and wait before the screenshot: a long hold leaves a stale hover marker
     that looks like a failed drop. Take a fresh screenshot after any system
     prompt as well; answering it can move what was on screen.
   - Native layout changes: text size is a state axis. The matrix is default,
     the owner's own setting (ask once, record it in the project's Agent
     Notes), the largest non-accessibility size (iOS xxxLarge) and one
     accessibility size, at every width the change creates. Read the renders;
     a check at only the default size is not proof for a narrow pane. On the
     simulator, reach the screen at default size first, then switch live with
     `timeout 30 xcrun simctl ui <udid> content_size accessibility-extra-large` (an open
     sheet re-lays out in place) and reset to `large` afterwards; host UI such
     as a link's context menu can overflow at extreme sizes and block the path.
  - A foldable is two layouts: test unfolded portrait and unfolded landscape,
     screenshot both, and state each column's width in each before
     recommending a layout. Do not defend an existing layout from one
     orientation's evidence; if the adapter lists only one unfolded
     orientation, report the missing one as an adapter finding.
   - When the change targets a device or form factor, before running or
     reporting Prove name the simulator and posture used (device name/UDID,
     folded or unfolded, orientation, size in points) and confirm it matches
     what the user tests on. Set the target up first, or say which posture is
     unreachable. A render on a stand-in device is layout evidence only, never
     device verification; label it so. When the owner names a device model,
     read the project record and `devicectl list devices` first; if a physical
     device and a simulator both match, ask which, or run the simulator and say
     plainly that hardware evidence is still pending. When the proof depends on
     a condition (keyboard up, network off, fold), the evidence must show that
     condition; a failed run before a passing one is a finding to explain, not
     noise.
   - A temporary on-device diagnostic ships with a visible on/off control in
     Settings and a visible build id in the same deploy, never only a hidden
     gesture, so the owner can confirm which build the device runs before
     judging it; tell them to fully close and reopen a home-screen app first.
7. **Prove the check can fail.** Toggle the old value back (or break the
   feature) for a moment, confirm the same check now fails, restore it, confirm
   it passes again. A check that cannot fail proves nothing. Show the toggle
   landed: diff the mutated file against its backup before running the check
   (non-empty, exactly the intended line); an empty diff is a failed mutation,
   not a passing test (`sed` exits 0 when nothing matches). The toggle must change behaviour on
   the executed path: disable the guarded branch or revert the exact fix, not
   flip a default or fallback value. If the check stays green, inspect the
   toggle's reachability and the check's oracle before accepting either. Hard-reload after
   each toggle and confirm the served code changed (e.g. the style or text you
   toggled); hot reload can keep the old code and fake a pass. Equivalent
   proofs: a test seen failing on the old code counts per test; a sweep run on
   main (the old code) that finds what the change removes. Still toggle the
   riskiest live UI path once. At any step, when `tabs_context` reports the
   browser pane hidden or a script with timer or rAF waits times out, show the
   pane or switch to Playwright at once: a hidden pane stalls timers and never
   runs entry animations, so animated properties (transform, opacity) read
   their initial values on both builds and prove nothing. If you must stay in
   it, pick a discriminator that survives without frames (presence in the DOM
   after the user action, a label, stored state). A temporary delay or forced
   failure in the scratch copy may open a timing window; remove it and grep
   for it before the gate.
8. **Report + approval gate.** Work through the bullets below, then show
   before/after evidence, the gate result, and what was not checked, and
   check the report against `criteria.md` in this folder. Stop.
   Commit, push, merge and deploy each need the user's explicit yes, unless the
   adapter records a standing approval for verified changes; then follow the
   adapter's scope exactly and report after.
   - App work (building or changing a web, phone or desktop app, including
     its backend; not a CLI, script, library or docs-only change): review the
     project's app feature checklist, if it keeps one
     (every item for a new app; for an existing app, the items
     relevant to the affected journey within the current verification budget)
     and mark each reviewed item covered, applicable gap, or not applicable
     with a brief reason in the report. It is a review prompt, not an
     instruction to add every feature: implement only authorized, useful
     changes, and add no dependency or extra scope for App feature checklist
     coverage. For a feature that stores user items, also review the full
     lifecycle (create, view, edit, delete) and test any duplicate detection
     across every intake path that can carry the same item (link vs file, URL
     variants, renamed copies); report a missing one as an applicable gap
     rather than building it unasked.
   - A visual change: run impeccable critique (design review with a laws-of-UX
     lens, plus detector, Hallmark static lint and a browser probe of touch
     targets and contrast) at the size the user uses, report the scored
     findings, let the user pick fixes (a misalignment you introduced is fixed
     regardless, below), rerun steps 5-7 on the fixed diff, and
     keep the evidence in the repo's docs; skip only for non-visual or one-line
     copy changes. Then send the final screenshots themselves, with captions
     and the host's file-sending tool, in the same message as the merge or
     deploy ask: the changed pages at the changed size plus one unchanged size
     as a regression check. Folder paths and pass counts are not showing.
   - A visible misalignment, uneven row height or clipped element you
     introduced and found in your own review (a segmented control a few pixels
     taller than the text input beside it) blocks the change. Fix it and rerun
     steps 5-7 before asking for ship approval (measure the elements with
     getBoundingClientRect and make heights match while keeping 44px tap
     targets), or, if a fix trades off something real, show the trade-off and
     ask before shipping.
     Never ship first and list the defect as a caveat.
   - Before asking the owner to open an app or page and report what they see,
     attempt the check yourself with the available tools (computer-use app
     screenshots and clicks, the browser pane, or a CLI/URI that opens the
     view), read the result (row counts, visible items) and report it with a
     screenshot or the observed values. Ask the owner to look only when you
     cannot reach the app (no access granted, or the tool refuses), and say
     which tool failed. A disposable test fixture (scratch notes to probe a
     filter) is created, read and cleaned up by you, in a copy or scratch
     storage per the Evidence rules; one in the owner's live app or vault
     needs their yes first.
   - Each check you could not run becomes a numbered device checklist in that
     same message: how to load the new build, then per item the screen path,
     the exact action and the expected result versus the old behaviour, grouped
     by device and setting, ending "tell me the step number if anything is
     off". When the owner has done the requested visual check themselves
     while agent mirroring is unavailable, record the result as owner-verified,
     distinct from agent screenshot evidence, and close the visual task; do not
     keep asking them to unlock, reconnect or repeat it unless an unresolved
     defect or a separately required test remains.
   - Before handing over an interactive preview or asking the owner to sign in
     in an automation browser, identify which browser and profile the tool
     controls and whether the preview is actually visible to them, and check
     an already authorized existing-session route before requesting another
     login. A headless navigation or queued open request is not proof of a
     visible window: state that limit and give a verified accessible URL.
   - Before telling the owner to use any in-app control, grep the app source
     for it and cite file:line; if it does not exist, describe the real
     mechanism, never a gesture or screen from platform habit. Every in-app
     step given to the owner is backed by a source reference or marked as not
     existing.
   - Say in one line how the owner gets the change: what is live now and what
     needs a new build (build number, TestFlight wait, open the app once).
   - A change that shows only under a condition: state the condition and name
     one real item in the owner's data where it is visible now, with the exact
     text to expect, found by a read-only query. If none qualifies, say so and
     say what action would make it appear.
   - Before a question at any step whose options depend on git state, re-run
     `git log --oneline -5 main` and `git status --porcelain` in that checkout.
     If the state changed, drop the question and say what changed. Never
     present "uncommitted" as fact from an older snapshot.
9. **Land.** After approval (or within the adapter's standing approval):
   - If the base branch moved since the branch was cut, merge it in and re-run
     the gate first. After any checkout or merge, file times prove nothing about
     a build (the newer-than-HEAD skip below included): rebuild from the landed
     commit, or compare the commit the build was made from with HEAD.
  - In a wait loop (checks, deploy), wrap each network CLI call such as
     `gh pr checks` in `timeout` and print a line per iteration; read the
     merge state yourself before telling the owner a deploy is in flight.
   - Stage explicit paths, not everything; check for files you did not make.
     List untracked image and data files and open a sample of any the owner
     supplied (screenshots, exports) for personal data before staging; leave
     personal ones untracked and say so in the report.
     After a blocked or denied tool call, treat every part of it as not run:
     re-apply the edits and checks as separate calls, handle the refused step
     as its block message says (or ask), and before committing confirm each
     intended change is present (grep a marker line or `git diff --stat`).
   - When other sessions may deploy the same project, announce that you are
     taking the base branch, deploy, then announce the new sha.
   - Deploy the way the adapter says (CI, hook, restart, manual). Then confirm
     production runs the new build — CI reporting the sha, or a process start
     time after the land — and that the change is in the live output (adapter's
     `deployed`). Before saying a visible change is live, load the same page
     the owner looks at in the browser pane, screenshot the affected region
     and include it; a curl plus grep on the HTML is not proof (the markup can
     be new while the page still shows stale cached data or a missing label).
     When a cache or TTL is involved, force the refresh, or say the exact
     minute it will refresh, and screenshot after that. In the deploy report
     also give the host's own deployment status for the merge commit and its
     URL (e.g.
     `gh api repos/<owner>/<repo>/commits/<sha>/status`), and name the commit
     that is the current production deployment when a later one redeployed on
     top. That report repeats step 8's owner bullets: the device checklist, how
     the owner gets the change, and where it is visible.
   - Restarting a live service replaces a working process: first prove the new
     one can start. From a cloud-synced folder, count dataless files across
     code, dependencies and build output (`find <dir> -flags +dataless | wc -l`)
     and hydrate them first. Run the build and the restart as separate steps
     (step 5's exit-code rule: `build | tail && restart` restarted after a
     killed build), and skip a rebuild whose output is newer than HEAD.
   - On a shared runtime (edge functions, cron jobs, a migration): list from
     the diff what changed, send a cheap read-only probe to each sibling
     service that did not, confirm it answers as before, and report both lists
     as the blast radius. The deploy is not done until then.
   - An approved write to live data (a land step, never part of verification;
     the Evidence rules still govern Prove): first run the exact logic on a
     copy in the scratchpad (`sqlite3 <db> ".backup '<scratch>/pilot.db'"`, or
     the store's own snapshot tool), scoped to one or two records the user
     names (propose them if none were named), show the before and after rows,
     and simulate the next scheduled process that touches them. Report what the
     pilot showed, then ask for the go on the live run. If the pilot subject is
     unsuitable, propose a better one rather than skipping the pilot.
   - Device builds: keep the project's established distribution channel (read
     the release recipe and recent delivery evidence) unless the owner changes
     it, and name it. Never swap a distributed app for a directly signed
     development copy, uninstall it, or lose its data. When an update changes
     storage identity, packaging or paths while users already have saved work,
     upgrade continuity gates the upload: on a simulator with the release's
     bundle id (never the owner's installed app), install the prior artifact,
     create and keep real user input entered through the app, verify its
     baseline, then upgrade without uninstalling. Require the same workspace,
     IDs and hierarchy to reopen with the original canonical bytes and draft
     opening baseline, a draft that visibly resumes, continuity after a cold
     relaunch, and one intentional save with storage readback. Hash retention,
     or success in a newly created replacement workspace, does not satisfy
     upgrade continuity. Preserve failure evidence and identity protections; do
     not upload while this gate is unverified. Before any TestFlight or App Store
     upload, export the archive locally and run `codesign -d --entitlements -` on
     every bundle (the app and each .appex); fail if a capability the source
     entitlements files declare is missing. When a feature works in dev builds but
     not in distributed ones, run this check first. Report archive, upload,
     processing, availability and owner-confirmed install separately. Before
     naming or archiving build N, read the evidence folders, the project
     record's latest upload line and the newest archive's CFBundleVersion; use
     max+1, say where the number came from, and check what code the newer
     builds were archived from so no peer session's shipped feature is dropped.
10. **Record.** Changelog/project docs per the adapter. Once the deploy is
    confirmed, flip the change's own changelog entry from "not yet deployed" to
    its PR number and deploy date: in the next PR if one is imminent, otherwise
    ask at once to open a docs-only PR (the same yes applies unless the
    adapter's standing approval covers it). The deploy is not reported done
    while that entry is stale. Report any change the run suggests for this
    skill or the adapter and log it as a task-observer observation.
11. **Cleanup.** Adapter's `cleanup`: stop only what you started, remove the
    worktree and branch (local and remote). Never delete evidence. At any step,
    when an approach is abandoned or replaced, at once and before continuing
    kill the processes it started (match a unique path such as its scratch
    profile dir), confirm with `pgrep` that none remain, and remove their temp
    dirs. Before closing, list the background tasks and processes this session
    started as stopped or still running.

## Evidence rules

- Real user path only: no internal setters or test-only endpoints to fake state.
- Each artifact names the feature and the entry point used.
- UI: text snapshot + screenshot. CLI: command, stdout, stderr, exit code.
  Mutation: a second, read-only view of the stored value. Count duplicates and
  repeated effects there, not in page text (a template can render each title twice).
- Unreachable path: report the attempted command and unmet precondition. Never
  count it as verified through another path.
- Never send real emails, payments or messages; never write production data.
  Before a proof run on a device or Mac store used in an earlier run, re-check
  that it still holds only invented data (sync may have been switched on
  since); if not, record "not checked" and hand the steps to the owner.
- Local or single-user apps: verify on a fresh copy of the real data, not an
  empty fixture, and point every write path of the copy (database, files,
  vault, backups) at scratch storage.

## New project: build its adapter

Answer five questions from the codebase, show the tools you would use (what each
does, why this app needs it), and wait for the user's yes:

1. **Surface** — what does a user actually touch? (web UI, CLI, API, app)
2. **Run** — how does it start locally, and how do you know it's ready?
3. **Drive** — how can an agent use it like a person? (browser pane,
   Playwright, CLI, simulator)
4. **Observe** — what proof can it capture? (snapshot, screenshot, logs, rows)
5. **Isolate** — can two copies run side by side? (ports, data dirs, worktrees,
   untracked config the copy needs, and where each of its writes lands)

Then write `verify-<project>` with `adapter-template.md` as the shape: the five
answers, a small `scripts/verify.sh` CLI (`start`, `gate`, `deployed`,
`cleanup`), how a deploy actually happens, and gotchas. Prefer tools the
project already has. Put it where every provider reads it:
`<repo>/.agents/skills/verify-<project>/` with a relative symlink at
`<repo>/.claude/skills/verify-<project>`, and say in the proposal which
providers will load it. Global cores go in `~/.agents/skills` with a
`~/.claude/skills` link.

Before the adapter gates a release, dry-run every subcommand on a throwaway
branch: `start` twice (port collision, and a port a just-stopped server left in
TIME_WAIT), `cleanup` (the port is free afterwards), `deployed` with a marker
that is present and one that is absent (both exit codes), and one land that
proves the deploy path restarts or rebuilds (start time or build id after the
land). Then try it once on a real change before calling it done. Add one line
to the project's provider-neutral instructions (PROJECT_INSTRUCTIONS.md or
AGENTS.md, not CLAUDE.md): "Before the first code edit, read the
verify-<project> skill; before calling any change done, show its evidence."
