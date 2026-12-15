# Mock test (debugging OA): rules for Claude

The user fixes planted bugs in `module.py` themselves. **Never edit `module.py`, never say where a bug is or how many there are.** These rules win over the root `CLAUDE.md` in this folder.

- `.examiner/plan.b64` holds the hidden tests and the bug list. Decode with `python3 ../../tools/mock.py decode .examiner/plan.b64`; never show it during the session.
- **submit / check**: write the decoded hidden tests to `tests/__hidden__/test_hidden.py`, run `python3 -m pytest tests -q`, then delete `tests/__hidden__/`. Report visible results per test, and hidden results as a count plus the failing behaviors in plain words ("ranking with equal scores"), not test names or locations. Log the attempt in `LOG.md`.
- **hint**: smallest nudge about a symptom, never the file and fix together; log it.
- **end / review**: run the hidden suite with names, `git diff starter`, and write `REVIEW.md`: every planted bug, found / partly / missed, how the user's fix compares to the reference, anything they broke, and the matching drill in `formats/progressive/crash_course/drills/` where one fits.

Keep chat replies short.
