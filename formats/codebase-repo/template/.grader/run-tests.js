#!/usr/bin/env node
// Runs the visible server and client test suites (the "Run Tests" button).
// Extra arguments are passed to both runners, e.g. `npm test -- -t "low stock"`.
const { spawnSync } = require('child_process');
const path = require('path');

const root = path.resolve(__dirname, '..');
const npm = process.platform === 'win32' ? 'npm.cmd' : 'npm';
const extra = process.argv.slice(2);

const suites = [
  ['server', ['--workspace', 'server', 'test', ...(extra.length ? ['--', ...extra] : [])]],
  ['client', ['--workspace', 'client', 'test', ...(extra.length ? ['--', ...extra] : [])]],
];

let failed = false;
for (const [name, args] of suites) {
  console.log(`\n===== ${name} tests =====\n`);
  const result = spawnSync(npm, args, { cwd: root, stdio: 'inherit', env: process.env });
  if (result.status !== 0) failed = true;
}

console.log(
  failed
    ? '\nSome visible tests failed.'
    : '\nAll visible tests passed. Hidden tests may still fail: run `npm run grade`.',
);
process.exit(failed ? 1 : 0);
