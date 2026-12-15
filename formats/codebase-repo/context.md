# Context: MERN CRUD repo practice

> **Layout update (2026-10-24):** the gym now lives in `codebasePrac/formats/codebase-repo/` (this file, `GUIDE.md` = the old gym README, `DEBUG-PATTERNS.md`, `tools/build-scenario.js`, and `template/`). Scenarios are generated as mocks under `codebasePrac/mocks/<date>-codebase-repo-<slug>/`; `fulfillment-center` is `mocks/2026-10-23-codebase-repo-fulfillment-center/`. Paths below that mention `repo-oa-gym/` or `scenarios/` are historical. `FORMAT.md` is the current authoring procedure.

This file hands off context from an earlier Claude session so a new Claude Code session can keep building with Shrish. It covers what the **MERN CRUD repo** format is, what has been built so far, every important design decision and **why** it was made, and what's next.

> **Spoiler note for Shrish:** this file never lists the planted bugs in the existing scenario. Section 8 names general bug *categories* that scenarios are built from. Skip it if you haven't done your first run yet.

---

## 1. Goal

Practice for **MERN CRUD repo** questions: OA and interview questions where you get an existing multi-file app (Express + MongoDB API, React UI), a README that describes the intended behavior, and a time limit (usually around 60 minutes). You fix bugs and sometimes add a small feature until visible and hidden tests pass.

The format isn't specific to one company. Amazon's OA "code repository" question is the best-documented example, but the same shape shows up across HackerRank Projects, take-home codebase screens, AI-assisted assessments, and live "here's our repo, fix this" interviews (see section 2).

**Origin:** this was built while Shrish prepared for an Amazon OA (Oct 2026), so Amazon's code repository question is the **template for now**: its time limit, README-as-spec, read-only files, visible + hidden tests, and AI-assistant rules shaped the first scenario and the grader. The repo should still fit other companies' versions of the format. When Shrish preps for a specific company whose format differs (ticket instead of README, different time limit, no hidden tests, live interviewer follow-ups), adapt the scenario to that company rather than forcing the Amazon shape.

The goal is a repo where Shrish can say "generate a mock test" and get a realistic, verified, timed practice scenario with a grader, plus a review afterwards.

**Roles:** Shrish writes all solution code. Claude builds scenarios, grades, and reviews. Claude never fixes his code during a session. That matches the existing `codebasePrac/CLAUDE.md` philosophy.

---

## 2. What this format looks like

### Where it shows up
- **Amazon OA, code repository question.** The most documented case; details below.
- **HackerRank Projects.** Many companies use it. Candidates get a multi-file codebase in a web IDE with a terminal, setters can hide test files and mark files read-only, and scoring is per test case.
- **AI-enabled / agentic assessments.** For example, CodeSignal's agentic assessments let candidates use Cursor, Claude Code or Codex on real-world requirements.
- **Codebase take-homes and live repo interviews.** Shrish's previous "ShowPass" OA (described below) is one.
- **Debugging rounds.** A working-looking app with planted bugs and a failing suite.

### What the real section looks like (Amazon's version, from HackerRank's candidate guide, Bugnik, PracHub and candidate reports)
- **Time:** about 60 minutes for one repository.
- **Stack:** you pick the framework before the question starts and **can't switch**. Reported options:
  - Node.js / **MERN** (HackerRank's Jan 2026 release notes mention full-stack MERN repos)
  - Java Spring Boot
  - Python Django
  - C++ in one 2026 report
- **Environment**
  - Full VS Code in the browser, with IntelliSense, a terminal, and a debugger.
  - Dependencies install automatically. Environment setup (up to about 1 minute) isn't counted against your time.
  - Autosave; no git needed.
- **Spec and rules**
  - `README.md` is the spec. Don't modify the README or files marked read-only.
  - **Don't change IDs or classes of existing UI elements**, because the unit tests depend on them.
- **Tasks:** bug fixing and feature building. Candidates mostly report bug fixing, with **3–8 bugs** per repository.
- **Grading**
  - A Run Tests button shows the visible tests. Hidden tests also count, so passing every visible test doesn't guarantee full marks.
  - You can resubmit as often as you like; the last autosaved code is graded.
  - HackerRank Projects' default scoring is JUnit-style: **equal points per test case, with partial credit**.
- **AI assistant**
  - It may be enabled. It gives "contextual and coding guidance without providing the full solution".
  - Using it isn't penalized, but **the transcript is visible to the evaluator**.
- **Recommended 60-minute plan** (Bugnik):

  | Minutes | What to do |
  |---|---|
  | 0–5 | Read the README and run the tests |
  | 5–10 | Fix anything that blocks every test (build errors, crashes) |
  | 10–45 | Fix failing tests one at a time, tracing route → controller → service → model, with minimal fixes |
  | 45–55 | Sweep the README for edge cases (boundaries, empty input, duplicates, error codes) |
  | 55–60 | Run everything once more and make sure your last change saved |

### Shrish's previous codebase OA ("ShowPass API", Django REST Framework)
The best real example of the format.
- **The app:** an event-ticketing API with venues, sections, orders, promo codes, payment webhooks, tickets with barcodes, and a waitlist. It used JWT auth, soft deletes everywhere, and idempotency keys.
- **Files that shipped with it:** `ARCHITECTURE.md`, `HELPER.md`, `event_caching.md` (likely the task ticket), and numbered curl scripts (`01_register_user.sh`).
- **The editor showed git blame, "User (43 minutes ago)"**, so the starting state was committed and his diff was trackable.
- **The bug families visible in it:**
  - Caching: a cache key that ignored `page`/`limit`, and no invalidation after writes.
  - Derived state: waitlist position computed from `count()` instead of max position.
  - Authorization holes: queries filtered by id but not owner, a status update with no organizer check, and an unauthenticated webhook.
  - Validation: bad input causing 500s (`int()` on query params, `KeyError`, `page=0`, no limit cap, no `order_by`).
  - Inconsistencies: two auth styles side by side, promo codes upper-cased on create but not on validate, float money, and non-transactional multi-writes.
- It read `payload['userId']` (camelCase) in Python, which suggests the OA was ported from a JS version and is offered in several stacks. The bug families carry over between stacks.

---

## 3. What exists right now

### 3a. Already in `codebasePrac/` (from before)
- `CLAUDE.md`: Python-only (3.10, pytest, standard library) examiner rules for progressive CodeSignal sessions, plus templates for codebase, low-level design, and debugging OAs. Its "Codebase OA" template is **Python-only and stdlib-only**, so it doesn't fit MERN CRUD repos.
- `crash_course/`: a guide, 4 drills, and a worked bank-system example, all for the progressive format.
- `sessions/2026-10-23-cloud-compute-credits/`: a progressive session that may still be in progress. Leave it alone.

### 3b. The MERN CRUD repo practice gym
It was delivered as **`repo-oa-gym.zip`** in the earlier chat. **It may not be in this folder yet.** If it's missing, ask Shrish to unzip it into `codebasePrac/`. The folder name `repo-oa-gym/` is just what it was called at first; renaming it (e.g. to `mern-crud-repo/`) is fine because nothing depends on the top-level name.

```
repo-oa-gym/
  README.md            what the format looks like + the 60-minute game plan
  CLAUDE.md            rules for authoring new scenarios (the scenario contract)
  DEBUG-PATTERNS.md    bug categories and their symptoms (meant to be read AFTER a first attempt)
  tools/build-scenario.js
  scenarios/fulfillment-center/
    README.md          the task statement (read-only)
    PRACTICE.md        commands for the user
    CLAUDE.md          in-session behavior: act as the limited HackerRank AI assistant
    package.json       npm workspaces: server, client
    package-lock.json  cross-platform lock (see decision D17)
    .git/              its own repo; the starting state is tagged `starter`
    .grader/           run-tests.js, grade.js, timer.js, reset.js, dev.js, hidden.b64, examiner.b64
    server/            Express 4 + Mongoose: src/{app,index,db,seed}.js, routes/, controllers/, services/, models/, middleware/, utils/; tests/ (Jest + Supertest)
    client/            React 18 + Vite: src/{App,api,format,main}.jsx|js, components/ProductList.jsx, ProductRow.jsx; src/__tests__/ (Vitest + Testing Library)
```

The top-level `README.md` and `CLAUDE.md` inside the gym were written with Amazon as the framing. Update their wording to the general MERN CRUD repo framing when convenient; the mechanics don't change.

**Scenario 1, `fulfillment-center`:**
- The app: an inventory and orders app with products, low-stock alerts, order placement and status changes, and a product list with search and pagination.
- **Contents:** 7 tasks. Six are planted bugs spread across server routing, services, error handling, and two client components. One is a feature stub that returns 501.
- **Tests:** 18 visible and 26 hidden, 44 in total.

**Verified results:**

| Check | Result |
|---|---|
| Untouched starter | 21/44 (visible 12/18, hidden 9/26). Every failure maps to a planted problem. |
| Reference fixes applied in a copy | 44/44 |
| Fresh unzip + `npm install` + test + grade | Same numbers as above |
| Reset | Restores every bug, removes added files, clears the timer |

**User commands, run inside a scenario:**

| Command | What it does |
|---|---|
| `npm install` | First time only; also downloads a MongoDB binary of about 100 MB. Do it before starting the timer. |
| `npm run timer:start` / `npm run timer` | Start the 60-minute clock / show time left |
| `npm test` | The "Run Tests" button: visible tests only. Extra args pass through: `npm test -- -t "name"` |
| `npm run test:server` / `npm run test:client` | One suite only |
| `npm run dev` | API on :4000 with a seeded in-memory MongoDB, UI on :5173 (Vite proxies `/api`) |
| `npm run grade` | Visible + hidden tests, score, elapsed time. Hidden results are shown as per-file counts only. |
| `npm run grade -- --reveal` | Names every hidden test. Use after the session. |
| `git diff starter` | Everything the user changed |
| `npm run reset -- --yes` | Back to the starting state |

**Decoding the answer notes for a review** (Claude only; the user doesn't read them):
`node -e "const z=require('zlib'),fs=require('fs');console.log(JSON.stringify(JSON.parse(z.gunzipSync(Buffer.from(fs.readFileSync('.grader/examiner.b64','utf8'),'base64'))),null,2))"`

---

## 4. Key decisions and why

### Stack
- **D1. MERN is the default stack.**
  - MERN is one of the most common stack options for this format (Amazon offers it; HackerRank ships full-stack MERN repos), and Shrish asked for MERN and Node.js specifically.
  - When an OA offers several stacks, you can't switch once the question starts. If Shrish plans to pick Django (his ShowPass OA was Django) or Spring Boot for a particular OA, build scenarios in that stack.
- **D2. Express 4, not Express 5.**
  - Most existing codebases, and likely the platforms' templates, are Express 4.
  - Express 4 doesn't forward rejected promises to error middleware. That makes "async route not wrapped" a realistic bug class with a distinctive symptom: the test **times out** instead of failing an assertion.
  - Express 5 would quietly remove that whole class.
- **D3. Mongoose, not the native MongoDB driver.** Reports describe the flow as Express routing → controller/service → MongoDB persistence. Real repos use schemas and models, and Mongoose behaviors produce testable edge cases: validation errors, `CastError` on malformed ids, duplicate-key `11000`. (The MongoDB tutorial video Shrish watched uses the native driver. That's fine for understanding, but not what these repos look like.)
- **D4. A layered server: routes → controllers → services → models, plus middleware and utils.**
  - The skill being tested is tracing one request across 3–4 files. Flat route files, like the tutorial's, wouldn't exercise that.
  - It also matches the reported "controller → service → repository" tracing advice.
- **D5. `app.js` exports `createApp()`; only `index.js` calls `listen()`.** Supertest can use the app without opening a port. Calling `app.listen()` when the module loads keeps the test process alive and hangs Jest.
- **D6. `mongodb-memory-server` for both tests and `npm run dev`, seeded with 14 products.**
  - Zero setup: no Atlas account, Docker, or network needed during practice.
  - Each test file gets a real, isolated MongoDB.
  - Set `MONGO_URI` to use a real database instead.
- **D7. Server tests use Jest + Supertest. Client tests use Vitest + React Testing Library + jsdom.**
  - Supertest exercises real HTTP behavior: status codes, JSON bodies, route matching.
  - Vitest is Vite-native, so there's no Babel/ESM/JSX configuration fight like Jest+Vite has. Its API is Jest-compatible.
  - Testing Library with `data-testid` mirrors the platform warning not to change element IDs or classes the tests rely on.
- **D8. Money is stored in integer cents (`priceCents`, `totalCents`).** This avoids float rounding in totals and gives exact equality assertions. ShowPass's float money was itself one of the smells.

### Grader
- **D9. `npm test` runs visible tests only; `npm run grade` adds hidden tests.** This copies the real split, where Run Tests shows only part of what's graded, and builds the habit of sweeping the README instead of trusting a green suite.
- **D10. Hidden tests ship as a gzip+base64 bundle (`.grader/hidden.b64`).**
  - During grading they're written into `server/tests/__hidden__/` and `client/src/__hidden__/`, run by the same runners, then deleted in a `finally` block. Those folders are also gitignored in case of a crash.
  - **Why encode them:** to stop *accidental* peeking. It's an honor system, not security; anyone determined can decode them.
  - **Why write them into the tree:** hidden tests need the same module resolution, config, and helpers as visible tests.
  - Rejected: a separate private repo or server for hidden tests. Too much setup for self-practice.
- **D11. Test counts are recorded at build time** (by counting lines that start with `test(` or `it(`).
  - If a suite crashes (syntax error, failed import), its tests count as failed instead of silently shrinking the total.
  - **Consequence:** hidden tests must not use `test.each`, conditional tests, or tests created in loops, because those break the count.
- **D12. Hidden results show per-file counts only by default.** Hidden test names are hints in themselves ("includes products whose stock equals the threshold"), so showing them mid-session would give answers away. `--reveal` is for the debrief.
- **D13. Read-only enforcement.**
  - `README.md` and the visible test folders are `chmod 444`; the zip preserves the permissions.
  - The grader keeps SHA-256 hashes of those files and warns if any changed. This mirrors the real rule that editing tests or the README doesn't count.
- **D14. Score = tests passed ÷ total, every test weighted equally.** This matches HackerRank Projects' default JUnit scoring (equal points per test, partial credit).
- **D15. The timer is a soft 60 minutes.**
  - Start time goes in `.grader/session.json`. `grade` reports elapsed time and flags overtime; nothing gets killed.
  - **Why:** the real platform autosaves and grades your last state rather than wiping work, so the clock is self-enforced. The grader also appends each run to `.grader/history.jsonl` to track progress over time.
- **D16. Each scenario is its own git repo, with the starting state tagged `starter`.**
  - Reset runs `git reset --hard starter` and `git clean -fd` (keeping `node_modules` and the history file). It refuses to run without `--yes`.
  - **Why a tag instead of `git checkout -- .`:** if Shrish commits his own work mid-session, a plain checkout would restore *his* commit. The tag always points at the true starting state.
  - `git diff starter` also powers the review.
  - **Watch out:** if `codebasePrac` itself becomes a git repo, each scenario becomes a nested repo. Don't `git add` it as a submodule by accident.
- **D17. `package-lock.json` is committed and regenerated with no `node_modules` present.**
  - The first lockfile, generated after a Linux install, contained only Linux builds of esbuild and rollup. That can break `npm install` for Vite on Shrish's Mac, a known npm issue with optional dependencies.
  - Regenerating it clean records the `darwin-arm64` and `darwin-x64` builds too.
- **D18. `forceExit: true` and a 10-second `testTimeout` in the Jest config.**
  - **Found while verifying:** with the async-error bug present, a hanging request kept Jest alive, so `npm test` never finished (killed after more than 5 minutes).
  - With `forceExit`, the stuck test fails after 10 seconds, which is the realistic symptom, and the run still completes.
  - **Tradeoff:** it hides open-handle leaks. That's acceptable because the gym isn't testing leak detection.
- **D19. Answer notes live in `.grader/examiner.b64`**, separate from the hidden tests. Each task records id, kind, layer, file, symptom, cause, fix, which tests catch it, and the lesson. A review needs causes and lessons, not just pass/fail, and keeping them encoded avoids spoilers.

### Scenario design
- **D20. Plant 4–7 problems across at least 3 layers, including the client.** Candidates report 3–8 bugs per repo. MERN repos split server and client, so finding which side of the boundary a bug is on is part of the skill.
- **D21. Include one small feature stub.** It returns 501 and is fully specified in the README. Feature building is a listed task type alongside bug fixing.
- **D22. Visible tests catch about half the problems; at least 2 are caught only by hidden tests.** This mirrors the real experience: the visible suite goes green and the score still isn't full. It trains the 45–55 minute README sweep.
- **D23. Every hidden test traces to a specific sentence in the README.** That keeps it fair: real hidden tests check the spec, so nothing should be impossible to work out from reading carefully. Boundaries ("less than or equal"), all-or-nothing rules, status codes, defaults, and caps are the usual sources.
- **D24. No hints in the code.** No comments, names, TODOs, or UI labels pointing at a planted bug. Real code doesn't announce its bugs, and one hint comment ruins a scenario.
- **D25. Bugs are independent.** Fixing one is never required to *see* another, so partial progress shows up in the score. The exception is when one bug naturally breaks several tests (e.g., a broken pagination window also breaks the search test). That's a deliberate lesson: fix it, rerun, then chase the rest.
- **D26. Use counts that don't divide evenly.** For example, 12 items at 5 per page leaves a partial last page, and a 14-product seed. Round numbers hide off-by-one and boundary errors.
- **D27. Write the README the way assessment platforms do.** Sections: Overview, Rules (read-only files, don't rename routes/exports/`data-testid`), Running, an API spec with exact JSON shapes and status codes, and a UI spec. Tests depend on exact shapes, so the spec has to be exact.
- **D28. Inside a scenario, Claude acts as a limited in-assessment AI assistant.**
  - Per the scenario `CLAUDE.md`, it explains code, errors, and concepts, but doesn't edit `src`, write the fix, point to the bug's location, or count the bugs. Hints escalate one step at a time. The fix is given only when Shrish says he gives up on a specific issue.
  - **Why:** platform assistants work this way and their transcripts can be visible to evaluators. Practicing with a Claude that writes fixes would train the wrong habit.
  - Saying `review` after the session runs grade with `--reveal`, `git diff starter`, decodes the answer notes, and gives a debrief per task.
- **D29. Spoiler discipline.**
  - Never print a scenario's bug list in chat.
  - `DEBUG-PATTERNS.md` is read *after* the first attempt.
  - When Shrish asked what knowledge gaps he had, the answer stayed at the topic level ("reading test output, Mongoose, Express middleware and error handling, tracing through layers") so it wouldn't point at specific bugs.

### Verification protocol (required before handing over any scenario)
- **D30.** Scenarios are only trustworthy if every failure is intended and the reference fix reaches 100%. A mistake in the scenario wastes a timed practice run.
  1. Grade the untouched starter with `--reveal`. Every failing test must map to a planted problem; nothing should fail for an unrelated reason.
  2. Apply the reference fixes in a **copy** and confirm `npm run grade` hits 100%.
  3. Confirm the delivered copy still contains every bug and scan for hint words (`bug|todo|fixme|hack|broken|wrong`).
  4. Commit, tag `starter`, then chmod 444 the README and visible tests.
  5. Test from a fresh copy: install, test, grade, reset.

### Environment notes for future sessions
- **D31. MongoDB binary.**
  - On Shrish's Mac, `npm install` downloads it normally; mongodb-memory-server v10 defaults to MongoDB 7.0.x.
  - In a **sandbox where `fastdl.mongodb.org` is blocked** (as it was in the earlier cloud session), use the binary from the conda-forge `mongodb` package instead:
    `MONGOMS_SYSTEM_BINARY=/path/to/mongod MONGOMS_VERSION=<its version> npm run grade`
    Setting `MONGOMS_VERSION` silences the version-conflict warning.
  - Install with `MONGOMS_DISABLE_POSTINSTALL=1` when the download would fail.

### Rejected alternatives
- **The Python-only `starter/` template already in `CLAUDE.md`:** stdlib-only means no frameworks, no HTTP, and no UI. MERN CRUD repos are framework-heavy.
- **MongoDB Atlas or Docker:** setup friction and network dependence.
- **Jest for the client:** Vite plus ESM/JSX configuration friction.
- **A hard stop at 60 minutes:** real platforms keep your autosaved work.
- **CodeSignal ICA–style generators** (e.g., TikeDev's `codesignal-ica-mock`): a different format, blank classes with progressive levels. TikeDev's `ai-enabled-coding-mock` skill was closer and informed D24 and D26 plus the verification protocol.
- **Public repos as the main practice:** RealWorld (`realworld-apps/realworld`, 84k stars) ships an OpenAPI spec and Hurl API tests (`HOST=http://localhost:3000/api ./run-api-tests-hurl.sh`). It's a good *supplementary* target, but it's build-from-spec, not debug-a-repo.

---

## 5. How to generate a new scenario (contract summary)

When Shrish says "new scenario: <domain>, <stack>, <minutes>":
1. Copy the structure of `scenarios/fulfillment-center/` exactly. Copy the `.grader/*.js` files, `PRACTICE.md` (renamed), and the scenario `CLAUDE.md` unchanged.
2. Build a realistic small app: a layered server and a client with a few components, with `data-testid` on everything tests touch. Use a **different domain and a different mix of bug categories** each time (see section 8). Domain ideas: hotel booking, delivery routes, warehouse returns, ride sharing, event tickets, library loans, subscription billing.
3. Write the hidden tests and `examiner.json` in a staging folder **outside** the scenario, using the same paths (`server/tests/__hidden__/x.hidden.test.js`, `client/src/__hidden__/X.hidden.test.jsx`). Then run:
   `node tools/build-scenario.js <stagingDir> scenarios/<slug>`
   This writes `hidden.b64` and `examiner.b64`, test counts, and read-only hashes.
4. Run the verification protocol (D30), then delete the staging folder.
5. Tell Shrish only that the scenario is ready, which stack it uses, and how long it should take. Nothing about what's broken.

**Other stacks:** keep the same README style, hidden-test bundle, commands (`npm test`, `npm run grade`, timer, reset), and verification. Adapt `grade.js` to the stack's runner: pytest with JSON output for Django, or Maven/Gradle JUnit XML for Spring Boot.

**Variations worth adding over time,** since the format appears in different shapes:
- A ticket-style task (`TICKET.md` plus an `ARCHITECTURE.md`, like ShowPass) instead of a full README spec.
- A feature-heavy scenario (one larger feature, fewer bugs).
- A live-interview variant: shorter (30–45 min), with Claude adding a follow-up requirement once the first task is done.

---

## 6. How Shrish works (collaboration preferences)
- He writes the solutions; Claude never edits his solution files during a session.
- Keep chat replies short and explanations light; long material goes in files.
- He wants important adjacent considerations flagged even when he didn't ask.
- He's on a MacBook Pro. He watched MongoDB's "ULTIMATE MERN Stack Complete Guide" to understand how the pieces fit, and is ready to start scenarios.

---

## 7. Open items / next steps
1. Get his first-run result on `fulfillment-center` (`npm run grade`, then `review` in the scenario folder), and use the misses to choose bug categories for scenario 2.
2. Build scenario 2 with categories not in scenario 1: authorization/ownership, caching, normalization, error mapping, validation gaps (see section 8).
3. Update the gym's top-level `README.md` and `CLAUDE.md` from the Amazon framing to the general MERN CRUD repo framing, and rename the folder if Shrish wants.
4. Optional: update `codebasePrac/CLAUDE.md` so its "Codebase OA" template points to the MERN gym, and scope the "Python 3.10, standard library only" rule to `sessions/` only. **Ask Shrish before editing** his existing `CLAUDE.md`.
5. Optional: a practice mode with the AI assistant and one without, since real assessments may or may not enable one.
6. If an upcoming OA offers several stacks and Shrish plans to pick a non-MERN one, port the format to that stack first.

---

## 8. Authoring reference: bug categories (spoilers for Shrish; meant for Claude)

| Category | Symptom | Where to look |
|---|---|---|
| Route order | A static path is treated as an `:id` or returns not found | Router registration order |
| Pagination math | `total` is right, but the wrong slice of items comes back | skip/offset formula, last partial page |
| Partial writes | A rejected request still changed data | validate-all-then-write; rollback |
| Unwrapped async / missing `next(err)` / missing `await` | The test **times out** instead of failing | Express 4 async handlers |
| Boundary operators | Fails exactly at the threshold | `<` vs `<=` against README wording, on server *and* client |
| Effect dependencies | A UI label changes but the data doesn't | `useEffect` dependency array |
| Normalization | Case or whitespace mismatches break lookups | Trim/lower/upper on both sides |
| Validation gaps | 500s or bad input accepted | Type, integer, range, and required checks → 400 |
| Error mapping | Wrong status code | Central error handler (CastError → 404, 11000 → 409) |
| Missing buckets | Empty groups missing from aggregates | Seed every key before filling |
| Ownership / auth | One user can reach another user's data | Every id query also filters by the current user |
| Stale cache | Writes don't show up, or every page looks the same | Cache key includes all params; invalidate on write |
| Derived-state drift | Counters or positions disagree with the source of truth | Recompute vs. incremental updates (e.g., `count()` vs max) |

`fulfillment-center` already uses some of these. Its `examiner.b64` lists exactly which ones, so decode it before choosing categories for a new scenario to avoid repeating them.

---

## Sources
- HackerRank, Preparing for your Amazon OA: https://candidatesupport.hackerrank.com/articles/1494260168-preparing-for-your-amazon-oa
- HackerRank Projects (scoring, hidden tests, read-only files): https://hackerrank-knowledge-base.help.usepylon.com/articles/8401114407-introduction-to-hackerrank-projects
- Bugnik, Amazon OA code repository question (2026): https://bugnik.com/guides/amazon-oa-code-repository-question
- PracHub, Amazon SDE Intern OA 2027 (MERN debugging): https://prachub.com/resources/amazon-sde-intern-oa-2027-coding-mern-debugging-work-style-and-what-comes-next
- Coditioning, Amazon AI-assisted coding assessment: https://www.coditioning.com/blog/207/amazon-swe-ai-assisted-coding
- CodeSignal agentic assessments: https://codesignal.com/resource/agentic-coding-assessments-data-sheet/
- TikeDev mock assessment skills: https://github.com/TikeDev/mock-coding-assessment-skills
- RealWorld spec and tests: https://github.com/realworld-apps/realworld
