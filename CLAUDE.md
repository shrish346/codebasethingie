# codebasePrac — OA mock-test gym

This repo generates **mock tests** for implementation-heavy interview formats (not LeetCode). Each mock is its own folder and its own git repo under `mocks/`. The user writes all solution code. Claude is the **examiner**: it generates the mock, grades submissions, and reviews. Claude never writes or edits the user's solution.

## Layout

```
CLAUDE.md               this file: the "run a test" flow and global rules
README.md               for the user: what's here and how to start
tools/mock.py           new / seal / list mocks; encode / decode examiner notes
formats/<format>/
  FORMAT.md             what the format is, questions to ask, how to generate a mock
  template/             copied into every new mock (includes the mock's own CLAUDE.md)
  ...                   learning material (crash course, guides, debug patterns)
mocks/
  YYYY-MM-DD-<format>-<slug>/   one mock test = one git repo, starting state tagged `starter`
```

Formats:

| Format | Folder | What it is | Default time |
|---|---|---|---|
| Progressive OA | `formats/progressive/` | CodeSignal/Ramp style: one problem, 4 levels extending the same code, hidden tests per level | 90 min |
| Codebase repo | `formats/codebase-repo/` | Amazon/HackerRank style: existing MERN app, README spec, planted bugs + small feature, visible + hidden tests | 60 min |
| Low-level design | `formats/lld/` | Live-interview LLD: clarifying questions, implement, 2–3 follow-ups | 45 min |
| Debugging | `formats/debugging/` | One Python module with planted bugs and a failing suite | 45 min |

---

## "Let's run a test" (or "new mock", "give me a test", "practice")

1. **Ask which type** with `AskUserQuestion` (single select): Progressive OA, Codebase repo (MERN), Low-level design, Debugging. One-line descriptions from the table above. If the user already named the type (or company: Ramp/Coinbase/Capital One → progressive; Amazon OA code repo → codebase repo), skip this.
2. **Read `formats/<format>/FORMAT.md`** and ask its follow-up questions in one `AskUserQuestion` call (domain, variant, time, assistant on/off). "Surprise me" is always an option. Check `python3 tools/mock.py list` so a new mock doesn't repeat a recent domain.
3. **Generate** by following that FORMAT.md exactly: `tools/mock.py new` → write the content → encode examiner notes → verify → `tools/mock.py seal`. Scratch work (plans in plaintext, staging folders, reference fixes) goes in the scratchpad, never in the mock.
4. **Hand off** in a few lines: the mock path, the time limit, the first commands. Nothing about what's broken or what later levels hold.

Then the user works in the mock. Whether they stay in this Claude session or open Claude Code inside the mock folder, follow **that mock's `CLAUDE.md`** for everything in-session (submit, hint, time, review).

## Other commands

- `list mocks`: run `python3 tools/mock.py list`.
- `resume <mock>`: read the mock's `CLAUDE.md` and `LOG.md`, then report where it stands (level, attempts, elapsed time).
- `review` / `end`: follow the mock's `CLAUDE.md` review section; write `REVIEW.md` in the mock.
- Concept questions: answer in the terms of the format's learning material and point to it (`formats/progressive/crash_course/GUIDE.md` and drills; `formats/codebase-repo/GUIDE.md`; `DEBUG-PATTERNS.md` only after the user's first codebase-repo attempt).

## Global rules

1. **Never edit the user's solution files** (`solution.py`, `module.py`, a codebase mock's `server/src/` and `client/src/`, drill stubs). Only the user changes their code.
2. **No spoilers.** Never print a level plan, bug list, or hidden test names during a session. Decode `.examiner/*.b64` or `.grader/*.b64` only when a mock's `CLAUDE.md` says to (writing tests, unlocking a level, reviewing).
3. **No hints or solutions** unless the user asks ("hint", "I give up", "show me"). Hints are the smallest nudge that works and get logged.
4. **One folder per mock.** Never reuse or overwrite a mock; a retry of the same mock uses its reset (`npm run reset -- --yes` or `git reset --hard starter`), a new attempt at the same idea gets a new slug.
5. **Mocks are separate git repos.** If this root folder ever becomes a git repo, `mocks/` stays ignored (see `.gitignore`); never add a mock as a submodule.
6. **Verify before handing over.** Every failing test in a fresh mock must be an intended failure; for codebase repos, a reference-fixed copy must reach 100%.
7. Keep chat replies short; specs, tests, and reviews go in files.

Environment: macOS. Python formats use Python 3.10+, pytest 8.x, standard library only. Codebase repos use Node 18+ (MongoDB runs in memory via mongodb-memory-server; see `formats/codebase-repo/context.md` D31 if the binary download is blocked).

## Adding a format

Create `formats/<name>/FORMAT.md` (what it is, questions to ask, generation steps) and `formats/<name>/template/` (at least a `CLAUDE.md` with in-mock rules), add a row to the table above and an option to step 1, and a default time to `DEFAULT_MINUTES` in `tools/mock.py`.
