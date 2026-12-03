# Criteria: verify-change

Corrections about what good looks like go in this file; corrections about how to work go in SKILL.md.

- [judged] The report shows before and after evidence from the running app, the gate result, and what was not checked.
- [judged] No checklist step was skipped; any impossible step is named with the reason.
- [judged] The gate result is the real exit code, never a piped or tail'd one.
- [judged] Each reported symptom is listed separately, as fixed (seen failing and then passing in the kind of environment the user saw it in) or as untested.
- [judged] The check was shown able to fail: the old value toggled back (or a test seen failing on the old code, or a sweep on main finding what the change removes), the same check failed, and it passed again after the restore.
- [judged] Evidence comes from the real user path, with no internal setters or test-only endpoints used to fake state.
- [judged] UI evidence is a text snapshot plus a screenshot.
- [judged] CLI evidence is the command, stdout, stderr and exit code.
- [judged] A mutation has a second, read-only view of the stored value.
- [judged] An unreachable path is reported with the attempted command and unmet precondition, never counted as verified through another path.
- [judged] Work happened in a fresh worktree or branch (or the build pipeline's own worktree), never the main checkout.
- [judged] No commit, push, merge or deploy happened without the user's explicit yes or within the exact scope of the adapter's recorded standing approval.
- [judged] No visible misalignment, uneven row height or clipped element introduced by the change shipped, nor was one listed as a caveat.
- [judged] For a visual change, the final screenshots (changed size plus one unchanged size) are sent, with captions, in the same message as the merge or deploy ask.
- [judged] The deploy report confirms production runs the new build (CI sha or process start time after the land) and the change is in the live output.
- [judged] A visible change is called live only with a screenshot of the same page the owner looks at; a curl plus grep on the HTML is not offered as proof.
- [judged] Each check that could not be run appears in the same message as a numbered device checklist: how to load the new build, then per item the screen path, the exact action and the expected result versus the old behaviour.
- [judged] A hang is reported as a hang, never as "still running".
- [judged] Verification sent no real emails, payments or messages and wrote no production data.
- [judged] Before closing, the background tasks and processes this session started are listed as stopped or still running.
- [judged] App work: the report marks each reviewed item of the project's app feature checklist, when it keeps one (every item for a new app, the items relevant to the affected journey within the verification budget for an existing app) as covered, applicable gap, or not applicable with a brief reason.
