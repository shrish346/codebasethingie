# Format: Low-level / object-oriented design round

A live-interview style round: design and implement a small system (rate limiter, LRU cache, parking lot, key-value store with TTL, elevator, splitwise) behind a minimal interface, then absorb 2–3 follow-up requirements one at a time. Graded on class boundaries, data-structure choice, complexity, and how well the design bends.

Environment: Python 3.10, pytest 8.x, standard library only.

## Questions to ask (after the user picks this format)

One `AskUserQuestion` call, recommended option first:
1. **System**: "Surprise me (Recommended)" or a named system.
2. **Time**: 45 min (Recommended), 60 min.

## Generating the mock

1. `python3 tools/mock.py new lld <slug> [--minutes N]`
2. Plan the base prompt and 2–3 follow-ups (each with what its hidden tests check). Encode the plan:
   `python3 tools/mock.py encode <scratch>/plan.json mocks/<mock>/.examiner/plan.b64`, then delete the plaintext.
3. Write `PROMPT.md`: the base problem only, deliberately a little under-specified the way interviewers are (the user should ask clarifying questions). No interface yet: the user proposes it.
4. `solution.py`: empty file with a one-line module docstring naming the system.
5. Copy the examiner prompt below into `INSTRUCTIONS.md`.
6. `python3 tools/mock.py seal mocks/<mock>`; tell the user the path and to start by asking clarifying questions.

### Examiner prompt
> Act as an interviewer for a low-level design round. Give me a prompt to design and implement **{system}** with a minimal interface. Let me ask clarifying questions first, and answer them the way an interviewer would (make me justify assumptions). After I implement it, add 2–3 follow-up requirements one at a time, the way a live interviewer would, each with hidden tests. At the end, review my class boundaries, data-structure choices, complexity, and how well the design absorbed the follow-ups.
