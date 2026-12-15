# Format: Progressive OA (CodeSignal / Ramp style)

One problem, 4 levels, ~90 minutes. Each level extends the same data structures (bank system, cloud storage, in-memory DB, file system, task scheduler, credits ledger). Every level is graded by hidden tests, and the next level unlocks only after the current one passes. The real skill is designing Level 1 so it doesn't bite you at Level 3 or 4.

Learning material: `crash_course/` (GUIDE.md, 4 drills, a solved bank system). Point the user there when a mock exposes a weak spot.

Environment: Python 3.10, pytest 8.x, standard library only, in solutions and tests.

---

## Questions to ask (after the user picks this format)

Ask in one `AskUserQuestion` call; put the recommended option first.
1. **Domain**: "Surprise me (Recommended)", or a specific archetype (bank/ledger, cloud storage, in-memory DB, file system, task scheduler). Don't repeat a domain used by a recent mock in `mocks/` unless asked.
2. **Time limit**: 90 min (Recommended), 60 min, untimed.

## Generating the mock

1. `python3 tools/mock.py new progressive <slug> [--minutes N]` (e.g. slug `cloud-compute-credits`).
2. **Design all 4 levels before writing anything.** Typical progression:
   - L1: CRUD on a dict-backed store
   - L2: a query or aggregation (prefix filter, top-N with a two-key sort like amount DESC then id ASC, formatted strings like `"acc1(40)"`)
   - L3: a new entity with constraints, or timestamp-driven events (scheduled cashback, jobs that finish at `t + duration`, expiring holds) handled by one helper every public method calls first
   - L4: time or history (`get_at(timestamp)`, backup/restore, merge, rollback, TTL)
   Make L3/L4 punish a sloppy L1 (scattered balance updates, no per-entity object, derived state that isn't kept in sync).
3. Write the full plan (each level's exact spec + the traps its tests will check) as JSON in the scratchpad, then encode it into the mock and delete the plaintext:
   `python3 tools/mock.py encode <scratch>/plan.json mocks/<mock>/.examiner/plan.b64`
4. Fill in the mock:
   - `SPEC.md`: header + conventions + **Level 1 only**. Exact signatures, types, return formats, failure behavior (`None`/`False`, never raise), and 1–2 worked examples, CodeSignal style. Leave edge cases for the tests.
   - `solution.py`: empty stub with the class and Level 1 method signatures (bodies `pass`). Nothing else.
   - `INSTRUCTIONS.md`: the filled examiner prompt below.
5. `python3 tools/mock.py seal mocks/<mock>`
6. Tell the user only: the mock path, the domain in one line, the time limit, and "say **start** to begin the clock". No hints about later levels.

### Examiner prompt (copy into INSTRUCTIONS.md, fill the braces)
> Act as a CodeSignal progressive-assessment examiner. Give me a 4-level problem in the style of the **{domain}** tasks. Show ONLY Level 1's spec, with exact method signatures and return formats. Don't give hints or solutions. When I submit, generate 15+ hidden-style test cases (including edge cases and exact output-format checks) as a runnable Python test file, then tell me pass/fail. Reveal the next level only after I pass. At the end, review my code for state-consistency bugs and extensibility, and tell me what a 5th level would have broken.

In-mock behavior (submit, hint, unlocking, review) lives in `template/CLAUDE.md`, which is copied into every mock.
