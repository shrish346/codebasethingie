# How to practice with this mock

This folder simulates a **codebase repo** OA question (Amazon's code repository question, HackerRank Projects, and similar): one existing MERN repository, about {{MINUTES}} minutes, several things broken, graded by visible and hidden tests. `README.md` is the task statement, exactly as you would see it on the platform.

## First time only

```bash
npm install
```

This also downloads a MongoDB binary for the tests (roughly 100 MB, once). After that, everything runs offline. Requires Node 18 or newer. Do it before starting the timer.

## One practice session

```bash
npm run timer:start     # starts the {{MINUTES}}-minute clock
# read README.md, then work in server/ and client/
npm test                # the "Run Tests" button: visible tests only
npm run timer           # time left
npm run grade           # visible + hidden tests, score, elapsed time
```

Rules, same as the real thing:

- Don't edit `README.md`, `server/tests/`, or `client/src/__tests__/`. The grader warns if you do.
- Don't rename routes, exports, or `data-testid` attributes.
- Don't open `.grader/*.b64`. They hold the hidden tests and the answer notes.

Useful while debugging:

```bash
npm test -- -t "some test name"   # run tests whose name matches
npm run test:server               # server suite only
npm run test:client               # client suite only
npm run dev                       # API on :4000 (seeded in-memory MongoDB), UI on :5173
```

## After the session

```bash
npm run grade -- --reveal      # names every hidden test and whether it passed
git diff starter               # everything you changed
```

In Claude Code, say **review** to get a debrief: which problems you fixed, missed, or patched badly, and what to drill next.

## Start over

```bash
npm run reset -- --yes         # discards all changes and clears the timer
```

## AI assistant mode

`.grader/config.json` sets `"assistant"`:
- `weak`: a weak debugging assistant, like the real one. Syntax help, reading error messages, explaining what a failing test means, narrowing which area to look at. It won't write the fix.
- `on`: stricter. Explains code and concepts only.
- `off`: tooling problems only, until time is up.

Practice at least once with it off.
