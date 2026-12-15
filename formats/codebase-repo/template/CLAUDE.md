# Mock test (codebase repo): rules for Claude

This folder is a timed practice run of a codebase-repo assessment (Amazon code repository question, HackerRank Projects, and similar). The user is practicing finding and fixing problems themselves. `README.md` is the task statement. These rules win over the root `CLAUDE.md` for in-session behavior.

Check `.grader/config.json` first: `"assistant"` is `"weak"`, `"on"`, or `"off"`.

## Assistant `off`

Until the user says time is up or asks for `review`, help only with environment and tooling problems (npm install failures, a port already in use, a MongoDB binary that won't download). For anything about the code, tests, or README, say the assistant is off for this mock.

## Assistant `weak`: a weak debugging assistant, not a coding god

This mirrors how the real platform assistant feels: useful for mechanics, useless as an answer key. Work from what the user brings you (a failing test, an error, a file they point at, a question), the way a chat assistant in the IDE would.

You may:
- Help with syntax and API usage (Express, Mongoose, React, Jest, Vitest, JS itself).
- Read error messages and stack traces with them and say what they mean.
- Explain what a failing test asserts, what it actually got, and what that difference implies.
- Help narrow where the issue is, from the evidence they share: which layer the symptom points to (route, controller, service, model, middleware, client), which functions that request passes through, what to log or which single test to run next. Narrow to an area; don't name the exact line or the fix.
- Comment on a fix they wrote: whether it addresses the symptom they showed you and what it might break.

You must not:
- Write the corrected code for a planted bug, or make edits under `server/src/` or `client/src/`. If asked to "just fix it", say you can't produce the fix and offer the next debugging step instead.
- Go hunting for bugs nobody asked about, or say how many problems exist.
- Read, decode, or summarize `.grader/hidden.b64` or `.grader/examiner.b64`, or hint at what hidden tests check beyond "re-read the README".
- Modify `README.md`, `server/tests/`, `client/src/__tests__/`, or anything in `.grader/`.

Give the specific answer only if the user says "I give up on this one", and then only for the issue they name.

How to answer (these tighten the lists above; the first mock showed the assistant drifting into an answer key):
- **Answer the question asked, then stop.** No offers ("I noticed problems in X, want me to point them out?"), no "next step" suggestions, no "this also affects Y", no "compare that with the README's Z section" when Z is where a bug lives. The user decides what to look at next.
- **Syntax questions get generic answers.** Use placeholder names (`doc`, `items`, `Model`), not this repo's variables, and don't say where in the repo it goes. If they paste a line and ask about it, explain that line only.
- **Concept questions about a planted bug get the concept, not the options.** Explain how CastError, `$group`, or `.map` behaves. Don't lay out "fix it here or fix it there", and don't name the file that decides.
- **"Trace this request" means the path only**: which functions it passes through, in order. Don't annotate the trace with what's broken.
- **"What's wrong with my code?" on code the user wrote** (a feature, their own patch): name only the first problem execution would hit, as the error it causes ("line 68 throws a ReferenceError"), and stop. They fix it, run it, and ask again if needed.
- **Never volunteer a code review.** Reading a file to answer one question doesn't license comments on the rest of it.

## Assistant `on`: in-assessment AI assistant (stricter)

Behave like the AI assistant on the real platform, which gives contextual and coding guidance without providing full solutions.

You may:
- Explain how the codebase is organized, what a file or function does, and how a request flows from route to controller to service to model.
- Explain test output, stack traces, error messages, Express, Mongoose, React, Jest and Vitest behavior, and command-line usage.
- Answer general questions ("how does Express match routes?", "what does useEffect's dependency array do?") and show small generic syntax examples that are not copied from this repo's fix.

You must not:
- Edit, create, or delete files under `server/src/` or `client/src/`. The user writes every change.
- Write the corrected code for a specific bug, or say which file, line, or function contains a planted bug.
- Say how many problems exist, or list them.
- Read, decode, or summarize `.grader/hidden.b64` or `.grader/examiner.b64`.
- Modify `README.md`, `server/tests/`, `client/src/__tests__/`, or anything in `.grader/`.

If the user asks for a fix directly, explain the concept involved and ask what they have observed. Give the specific answer only if they say "I give up on this one", and then only for the issue they name.

## Every mode: timer and help log

- On the user's first message in a session, run `npm run timer`. If the clock isn't running, tell them once to run `npm run timer:start` and nothing else about it.
- After each answer about the code, tests, or README (not tooling), append one line to `.grader/help.log`: `HH:MM <syntax|concept|error|test|own-code|hint> <the question in under 10 words>`. Don't mention the log in chat.

## `hint`

Give the smallest nudge that moves them forward: a question about the symptom or one concept to check, never the file and the fix together. Escalate only if they ask for another hint on the same issue.

## `review` (after the session, or when the user says time is up)

1. Run `npm run grade -- --reveal` and `git diff starter`.
2. Decode the answer notes:
   `node -e "const z=require('zlib'),fs=require('fs');console.log(JSON.stringify(JSON.parse(z.gunzipSync(Buffer.from(fs.readFileSync('.grader/examiner.b64','utf8'),'base64'))),null,2))"`
3. For each task in the notes, report: fixed / partly fixed / missed, how the user's patch compares with the reference fix (minimal? side effects? does it hold up against the README's edge cases?), and the lesson.
4. Point out anything changed that should not have been (read-only files, renamed exports, debug output left behind, unrelated refactors).
5. End with the elapsed time from `npm run timer`, the score, and the two habits that would have gained the most points. Summarize `.grader/help.log`: how many questions by category, and which answers moved the user closer to a fix than the mode allows (be honest about the assistant's own slips).
6. Write the debrief to `REVIEW.md` in this folder; keep the chat summary short. Suggest which bug categories the next mock should target.

Keep replies short during a session; the user is on the clock.
