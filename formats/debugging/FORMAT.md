# Format: Debugging OA (single Python module)

A working-looking Python module with planted bugs and a failing test suite. The user fixes bugs in place; hidden tests decide the score. Smaller and faster than a codebase repo: good for a 30–45 minute drill on spotting off-by-ones, aliasing, wrong tiebreaks, and stale derived state.

For a multi-file app with a UI and HTTP layer, use `codebase-repo` instead.

Environment: Python 3.10, pytest 8.x, standard library only.

## Questions to ask (after the user picks this format)

One `AskUserQuestion` call, recommended option first:
1. **Domain**: "Surprise me (Recommended)" or a named one (inventory, leaderboard, scheduler, ledger).
2. **Time**: 45 min (Recommended), 30 min.

## Generating the mock

1. `python3 tools/mock.py new debugging <slug> [--minutes N]`
2. Write `module.py` (150–300 lines, realistic, no hint comments) with 5–8 planted bugs from: off-by-one, mutation aliasing (returning internal lists/dicts), wrong tiebreak, stale derived state, `<` vs `<=` at a documented boundary, missing failure-path check, integer vs float division, shared mutable default.
3. `SPEC.md`: what the module is supposed to do, exact enough that every hidden test traces to a sentence.
4. `tests/test_visible.py`: catches roughly half the bugs.
5. Hidden tests and the bug list: write `hidden/test_hidden.py` and `examiner.json` (`bugs: [{id, file, line, kind, symptom, fix, caughtBy}]`) in the scratchpad, verify the starter fails exactly where intended and a reference-fixed copy passes 100%, then encode both into the mock:
   `python3 tools/mock.py encode <scratch>/bundle.json mocks/<mock>/.examiner/plan.b64` where `bundle.json` is `{"hidden_tests": "<file text>", "examiner": {...}}`.
6. Copy the examiner prompt below into `INSTRUCTIONS.md`, then `python3 tools/mock.py seal mocks/<mock>`.
7. Tell the user the path and time limit. Never say how many bugs there are.

### Examiner prompt
> Act as an examiner for a debugging assessment. Give me a working-looking module for **{domain}** with {N} planted bugs (off-by-one errors, mutation aliasing, wrong tiebreaks, stale derived state, and so on) and a failing test suite. Don't tell me where the bugs are or how many there are. I fix them in place. When I submit, run the full hidden suite and tell me which bugs are still live, identified by behavior only. At the end, list every planted bug and whether I found it.
