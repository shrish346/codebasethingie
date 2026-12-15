#!/usr/bin/env node
// Restores the repository to its starting state so you can retry the scenario.
// Discards every change you made. Requires `npm run reset -- --yes`.
const { execSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');

if (!process.argv.includes('--yes')) {
  console.log('This discards ALL of your changes and restarts the scenario.');
  console.log('If you are sure, run: npm run reset -- --yes');
  process.exit(0);
}

if (!fs.existsSync(path.join(root, '.git'))) {
  console.error('No git history found, so the starter state cannot be restored automatically.');
  console.error('Re-extract the scenario from the zip instead.');
  process.exit(1);
}

execSync('git reset --hard starter', { cwd: root, stdio: 'inherit' });
execSync('git clean -fd -e node_modules -e .grader/history.jsonl', { cwd: root, stdio: 'inherit' });

const sessionFile = path.join(__dirname, 'session.json');
if (fs.existsSync(sessionFile)) fs.unlinkSync(sessionFile);

console.log('Scenario reset to its starting state. Start the timer again with `npm run timer:start`.');
