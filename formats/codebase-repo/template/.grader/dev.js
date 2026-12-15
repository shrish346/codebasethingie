#!/usr/bin/env node
// Starts the API (:4000) and the UI (:5173) together. Ctrl+C stops both.
const { spawn } = require('child_process');
const path = require('path');

const root = path.resolve(__dirname, '..');
const npm = process.platform === 'win32' ? 'npm.cmd' : 'npm';

const children = ['server', 'client'].map((workspace) => {
  const child = spawn(npm, ['--workspace', workspace, 'run', 'dev'], { cwd: root, env: process.env });
  const prefix = `[${workspace}] `;
  const relay = (stream, target) =>
    stream.on('data', (chunk) => {
      chunk
        .toString()
        .split('\n')
        .filter(Boolean)
        .forEach((line) => target.write(prefix + line + '\n'));
    });
  relay(child.stdout, process.stdout);
  relay(child.stderr, process.stderr);
  return child;
});

function stopAll() {
  children.forEach((child) => child.kill('SIGINT'));
  process.exit(0);
}

process.on('SIGINT', stopAll);
process.on('SIGTERM', stopAll);
