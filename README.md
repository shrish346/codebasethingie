# codebasePrac

A gym for implementation-heavy OAs and interviews. Every practice run is a **mock test**: its own folder (and git repo) under `mocks/`, generated on demand.

## Start a mock

Open Claude Code in this folder and say:

> let's run a test

Claude asks which type, asks a couple of follow-ups (domain, time, assistant on/off), then generates the mock and tells you where it is and how to start.

| Type | What you get |
|---|---|
| **Progressive OA** (CodeSignal / Ramp) | One problem, 4 levels that extend the same code. Say `start`, write `solution.py`, say `submit` for hidden tests; the next level unlocks when you pass. |
| **Codebase repo** (Amazon OA / HackerRank) | An existing MERN app with a README spec and planted bugs. `npm install`, `npm run timer:start`, `npm test`, `npm run grade`. |
| **Low-level design** | A live-interview prompt: ask clarifying questions, implement, absorb follow-ups. |
| **Debugging** | One Python module with planted bugs and a failing suite. |

Say `review` when you're done (or time's up) for a written debrief in the mock's `REVIEW.md`.

## Layout

```
formats/            one folder per test type: its rules, template, and learning material
  progressive/crash_course/   guide, drills, and a solved example for progressive OAs
  codebase-repo/GUIDE.md      what codebase-repo OAs look like + a 60-minute plan
mocks/              your mock tests, one per folder: YYYY-MM-DD-<type>-<slug>/
tools/mock.py       python3 tools/mock.py list   (also: new, seal, encode, decode)
```

Inside a codebase-repo mock, `git diff starter` shows everything you changed and `npm run reset -- --yes` starts over. In a Python mock, `git diff starter -- solution.py` does the same.
