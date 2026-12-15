# Codebase repo OA: guide

Practice for **codebase repo** questions: Amazon's OA code repository question, HackerRank Projects, codebase take-homes, and live "here's our repo" interviews: you get an existing multi-file app, a README that describes how it should behave, and about an hour to make it pass visible and hidden tests.

## Start practicing

From the repo root, tell Claude Code **"let's run a test"** and pick *Codebase repo*. It generates a fresh mock under `mocks/`. Then:

```bash
cd mocks/<the-new-mock>
npm install            # once per mock; also downloads a MongoDB binary for the tests
npm run timer:start
```

Open that mock's `README.md` (the task) and go. `PRACTICE.md` in the mock lists every command. Requires Node 18+.

## What the real section looks like

Amazon's version, from candidate reports and HackerRank's own Amazon OA guide (other companies vary the time, the spec style, and whether hidden tests exist):

- It comes **after** the algorithm question, and you can't go back once you move on.
- You choose the framework before it starts and can't switch. Reported options include Node.js/MERN, Java Spring Boot and Python Django.
- About 60 minutes, one repository. Mostly bug fixing (reports range from 3 to 8 bugs), sometimes a small feature.
- A browser VS Code with a terminal and debugger. `README.md` is the spec; some files are read-only; don't change element IDs or classes the tests rely on.
- **Run Tests** shows visible results; hidden tests also count. Submit as often as you like; your last autosaved code is graded.
- An AI assistant may be enabled. It explains code and errors but doesn't write full solutions; using it isn't penalized, and the transcript is visible to the evaluator.

## A 60-minute game plan

1. **0–5 min:** read the whole README, run the tests once, and write down which tests fail.
2. **5–10 min:** fix anything that blocks every test (syntax errors, crashes, a server that won't start).
3. **10–45 min:** take failing tests one at a time. Trace the request (route → controller → service → model, or component → effect → API call), make the smallest fix, rerun.
4. **45–55 min:** sweep the README for edge cases the visible tests don't cover. Hidden tests live here.
5. **55–60 min:** run everything, remove debug logging, make sure your last change saved.

Don't rewrite working code, and don't refactor while you're on the clock.

## After your first attempt

`DEBUG-PATTERNS.md` lists the bug categories these assessments are built from and the symptom that gives each one away. Read it **after** your first run of a scenario, since it spoils the general patterns.

## How mocks are built

`FORMAT.md` holds the rules Claude follows: same layout and grader, planted bugs spread across layers, hidden tests drawn from the README, and a verification pass before the mock is handed to you. Ask for a Django or Spring Boot variant if you plan to pick that stack on test day.
