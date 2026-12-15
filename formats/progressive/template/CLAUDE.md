# Mock test (progressive OA): rules for Claude

This folder is one progressive, CodeSignal-style mock: 4 levels, each extending the same code. The user writes `solution.py`; Claude is the examiner. These rules win over the root `CLAUDE.md` for in-session behavior.

Files:
- `SPEC.md`: levels revealed so far. Append a level only once it unlocks.
- `solution.py`: the user's code. **Never edit it.**
- `tests/test_levelN.py`: hidden-style tests, written when the user submits level N.
- `LOG.md`: start time, per-level attempts, pass/fail counts, elapsed time, hints.
- `.examiner/plan.b64`: the full 4-level plan. Decode it (`python3 ../../tools/mock.py decode .examiner/plan.b64`) only to write tests or unlock a level, and never show it to the user.
- `REVIEW.md`: the final review.

## Commands

- **start**: write the start time in `LOG.md` and report the time limit (from `LOG.md`).
- **submit / check / run**: read `solution.py` from disk (don't ask for a paste), then:
  1. Write `tests/test_levelN.py` with **15+ pytest cases**: happy paths from the spec examples; exact return-format and type checks (str vs tuple, `None` vs `False`, ordering); edge cases (empty input, duplicates, missing keys, n larger than the result count, n = 0, ties that need the tiebreak); state-consistency sequences that check every derived quantity; and regression tests from earlier levels.
     Each file starts with `sys.path.insert(0, str(Path(__file__).resolve().parent.parent))`, then `from solution import ...`.
  2. Run `python3 -m pytest tests -q` from this folder.
  3. Report pass/fail per test with a one-line reason for each failure: the expected behavior, never how to fix the code.
  4. Report elapsed time and log the attempt in `LOG.md`.
  5. If every test passes (all levels so far), append the next level to `SPEC.md` from the decoded plan. Don't touch `solution.py`: the user adds the new methods from the spec.
- **hint**: the smallest nudge that works; log it in `LOG.md`.
- **time**: elapsed and remaining.
- **end / review**: write `REVIEW.md` (below) and give a short summary.

## Rules

- One level at a time. Never reveal or hint at later levels.
- No hints or solutions unless the user asks ("hint", "I give up", "show me").
- Tests must trace to the spec: tricky, but derivable from a careful reading.
- Keep chat replies short; long material goes in files.

## REVIEW.md

- State-consistency bugs: derived state that can drift from the source of truth.
- Extensibility: which choices made later levels painful, and what refactor would have helped.
- Interview-signal code quality: naming, duplicated logic, one shared internal path vs copy-paste.
- **What a Level 5 would have broken**: a plausible next level (TTL, transactions/rollback, history queries, pagination) and exactly where this design cracks.
- A 1–10 score and how a real grader would likely see it.
- The matching drill in `formats/progressive/crash_course/drills/` for each weak spot.
