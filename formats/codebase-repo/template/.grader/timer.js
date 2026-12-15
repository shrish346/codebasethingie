#!/usr/bin/env node
// `npm run timer:start` starts a timed session; `npm run timer` shows time left.
// The limit comes from .grader/config.json (`limitMinutes`), defaulting to 60.
const fs = require('fs');
const path = require('path');

const SESSION_FILE = path.join(__dirname, 'session.json');
const CONFIG_FILE = path.join(__dirname, 'config.json');

function readLimit() {
  try {
    return Number(JSON.parse(fs.readFileSync(CONFIG_FILE, 'utf8')).limitMinutes) || 60;
  } catch {
    return 60;
  }
}

const LIMIT_MINUTES = readLimit();

function readSession() {
  try {
    return JSON.parse(fs.readFileSync(SESSION_FILE, 'utf8'));
  } catch {
    return null;
  }
}

function formatDuration(ms) {
  const totalSeconds = Math.max(0, Math.floor(ms / 1000));
  const minutes = Math.floor(totalSeconds / 60);
  const seconds = totalSeconds % 60;
  return `${minutes}m ${String(seconds).padStart(2, '0')}s`;
}

function status() {
  const session = readSession();
  if (!session) return null;
  const elapsed = Date.now() - new Date(session.startedAt).getTime();
  const limitMs = session.limitMinutes * 60 * 1000;
  return { session, elapsed, remaining: limitMs - elapsed, over: elapsed > limitMs };
}

function main() {
  const command = process.argv[2];
  if (command === 'start') {
    const existing = readSession();
    if (existing && !process.argv.includes('--force')) {
      console.log(`A session already started at ${existing.startedAt}. Use \`npm run timer:start -- --force\` to restart it.`);
      return;
    }
    const session = { startedAt: new Date().toISOString(), limitMinutes: LIMIT_MINUTES };
    fs.writeFileSync(SESSION_FILE, JSON.stringify(session, null, 2));
    const end = new Date(Date.now() + LIMIT_MINUTES * 60 * 1000);
    console.log(`Timer started: ${LIMIT_MINUTES} minutes. Time is up at ${end.toLocaleTimeString()}.`);
    console.log('Start by reading README.md, then run `npm test`.');
    return;
  }
  const s = status();
  if (!s) {
    console.log('No session running. Start one with `npm run timer:start`.');
    return;
  }
  if (s.over) {
    console.log(`Time is up: ${formatDuration(s.elapsed)} elapsed (limit ${s.session.limitMinutes}m).`);
  } else {
    console.log(`${formatDuration(s.elapsed)} elapsed, ${formatDuration(s.remaining)} remaining.`);
  }
}

if (require.main === module) main();

module.exports = { status, formatDuration };
