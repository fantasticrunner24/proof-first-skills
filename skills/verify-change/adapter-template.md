---
name: verify-<project>
description: <Project> adapter for verify-change. Use for any change to <project> before calling it done.
---

# Verify <project>

Follow `verify-change` (the checklist). This file holds <project>'s values.

## Five answers

- **Surface:** <what users touch>
- **Run:** <start command, port, ready signal; what reloads live vs needs a restart>
- **Drive:** <tool and how to open the entry point>
- **Observe:** <evidence types, viewports>
- **Isolate:** <worktree path, port, data copy, untracked config the copy needs, where its writes land>

## CLI — `scripts/verify.sh`

| Step | Command |
|------|---------|
| Isolate | `verify.sh start <name> [port]` |
| Gate | `verify.sh gate <name>` |
| Land | `verify.sh deployed <marker> [path...]` — key pages answer, marker served, new build running |
| Cleanup | `verify.sh cleanup <name>` |

## Land (deploy)

<how a deploy happens (CI, hook, restart, manual), what skips it, how to see the new build is running>

## Record

<changelog path and format, docs to bump>

## Gotchas

- <false alarms, commands that hang, ports refused, read-only systems>
