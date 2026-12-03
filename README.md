# proof-first-skills

Agent skills that make a coding agent show evidence before it says "done".

They work with Claude Code and other agents that load `SKILL.md` folders. Each
one was written after a real failure in day-to-day work, then tightened each
time it failed again.

## Skills

| Skill | What it does |
|---|---|
| `verify-change` | Proves a code change in the real app, from an isolated worktree to the live deploy, with evidence at each step. Project details live in a small per-project adapter (`adapter-template.md`). |
| `rf-sdd-pipeline` | Runs a written plan with one model building against a contract and a separate reviewer checking it. The controller verifies by running the proof, not by re-reading the diff. |
| `approval-execution-hygiene` | Stops a commit from running on a failed test: no chaining a commit behind a pipeline whose exit code is not the test's. |
| `provider-capability-probe` | Calls a gateway, local service or API once per capability with a real sample before a spec depends on it, and records a dated table. |
| `duo-side-rail` | Putting an app's own controls in the side rail of an unfolded iPhone Duo, with simulator proof steps. |

## Install

Copy a skill folder into your agent's skills directory, for example:

```bash
cp -R skills/verify-change ~/.claude/skills/
```

## Notes

- These came from one person's setup. Where a skill mentions "the owner", a
  project record or an adapter, substitute your own.
- `rf-sdd-pipeline` needs the third-party skills `rocket-fuel` and
  `superpowers` installed (it reads their references) and applies
  `loop-engineering`. `verify-change` mentions `task-observer` for logging;
  that part is optional.
- `duo-side-rail` builds on Apple's `app-resizability` skill, which is not
  included here.

## Licence

MIT. See `LICENSE`.
