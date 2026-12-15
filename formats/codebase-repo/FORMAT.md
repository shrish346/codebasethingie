# Format: Codebase repo OA (MERN by default)

You get an existing multi-file app (Express + MongoDB API, React UI), a README that is the spec, and ~60 minutes to fix planted bugs and sometimes build a small feature until visible and hidden tests pass. Amazon's OA code repository question is the best-documented example; HackerRank Projects, codebase take-homes, and live "here's our repo" interviews share the shape.

- `GUIDE.md`: for the user. What the format looks like and a 60-minute game plan.
- `DEBUG-PATTERNS.md`: bug categories and symptoms. The user reads it **after** a first attempt.
- `context.md`: full design history (decisions D1–D31, verification protocol, environment notes). Read it before authoring a new scenario.
- `tools/build-scenario.js`: bundles hidden tests + answer notes into a mock's `.grader/`.
- `template/`: the domain-agnostic skeleton copied into every mock (grader, timer, reset, configs, DB helpers, in-mock `CLAUDE.md`, `PRACTICE.md`).

---

## Questions to ask (after the user picks this format)

Ask in one `AskUserQuestion` call; put the recommended option first.
1. **Domain**: "Surprise me (Recommended)" or a named domain (hotel booking, delivery routes, library loans, subscription billing, ride sharing, ...). Avoid domains already in `mocks/`.
2. **Variant**: README bug-fix, 60 min (Recommended) · ticket-style (`TICKET.md` + `ARCHITECTURE.md`, like ShowPass) · feature-heavy (one bigger feature, fewer bugs) · live interview, 30–45 min with a follow-up requirement once the first task is done.
3. **AI assistant**: weak (Recommended: helps with syntax, error messages, what a failing test means, and narrowing the area; never writes the fix) · on (stricter: explains code and concepts, never narrows location) · off (tooling help only).
4. **Stack**, only if the user mentions an upcoming OA that offers several stacks: MERN (default), Django, Spring Boot.

## Generating the mock

Default stack: Express 4 + Mongoose + React (Vite); Jest + Supertest + mongodb-memory-server on the server; Vitest + Testing Library on the client.

1. `python3 tools/mock.py new codebase-repo <slug> --minutes 60 --assistant weak --title "<App Name>"`
   The template already has: `.grader/` (run-tests, grade, timer, reset, dev, config.json), root/server/client `package.json`, `package-lock.json`, `jest.config.js`, `vite.config.js`, `server/src/{db,index}.js`, `asyncHandler`, `HttpError`, `server/tests/helpers/db.js`, `client/{index.html,src/main.jsx,src/setupTests.js}`, `CLAUDE.md`, `PRACTICE.md`.
2. Build the app on top, with the planted problems:
   - `README.md` in assessment style: Overview, Rules (read-only files; don't rename routes, exports, `data-testid`), Running, an API spec with exact JSON shapes and status codes, a UI spec.
   - Server: `app.js` exporting `createApp()` (only `index.js` listens), `routes/`, `controllers/`, `services/`, `models/`, `middleware/errorHandler.js`, `utils/`, `seed.js` (a count that doesn't divide evenly, e.g. 14).
   - Client: `App.jsx`, `api.js`, a few components with `data-testid` on everything tests touch, `styles.css`.
   - Visible tests in `server/tests/*.test.js` and `client/src/__tests__/*.test.jsx`.
   - Money in integer cents. Counts that don't divide evenly.
   - If you add a dependency, regenerate `package-lock.json` with no `node_modules` present (D17).
3. Design rules:
   - Plant 4–7 problems from `context.md` §8 across at least 3 layers including the client, plus at most one feature stub (returns 501, fully specified in the README). Use a different mix than earlier mocks: decode their `examiner.b64` to check.
   - **No hints in code**: no comments, names, TODOs, or labels pointing at a bug.
   - Visible tests catch about half; at least 2 problems are caught only by hidden tests. Every hidden test traces to a README sentence.
   - Bugs are independent (one bug may fail several tests).
   - Hidden tests: no `test.each`, loops, or conditional tests (the grader counts `test(`/`it(` lines).
4. Write hidden tests and `examiner.json` (`title`, `tasks: [{id, kind, layer, file, symptom, cause, fix, caughtBy, lesson}]`) in a staging folder in the **scratchpad**, mirroring mock paths (`server/tests/__hidden__/x.hidden.test.js`, `client/src/__hidden__/X.hidden.test.jsx`). Then:
   `node formats/codebase-repo/tools/build-scenario.js <staging> mocks/<mock>`
5. Verify (required, D30):
   1. `npm install`, then `npm run grade -- --reveal` on the starter: every failure maps to a planted problem.
   2. Apply the reference fixes in a **scratchpad copy**; `npm run grade` must hit 100%.
   3. The mock still has every bug; scan for hint words (`bug|todo|fixme|hack|broken|wrong`).
   4. Leave `node_modules` (saves the user an install), but delete `.grader/results/`, `.grader/history.jsonl`, and `.grader/session.json` so the user's first run starts clean.
6. `python3 tools/mock.py seal mocks/<mock>` (commits, tags `starter`, chmods README and visible tests to 444).
7. Delete the staging folder. Tell the user only: the mock path, stack, time limit, `npm install` first, then `npm run timer:start`. **Never print the bug list.**

Other stacks: keep the README style, hidden-test bundle, and npm commands; adapt `grade.js` to the runner (pytest JSON for Django, JUnit XML for Spring Boot). Add the stack's read-only globs to `READ_ONLY` in `tools/mock.py`.

In-mock behavior (assistant mode, hints, review) lives in `template/CLAUDE.md`.
