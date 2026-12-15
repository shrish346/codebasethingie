#!/usr/bin/env node
// Runs the visible tests plus the hidden tests and prints a score.
//   npm run grade               -> counts for hidden tests
//   npm run grade -- --reveal   -> also names each hidden test (use after a session)
const { spawnSync } = require('child_process');
const crypto = require('crypto');
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');
const timer = require('./timer');

const root = path.resolve(__dirname, '..');
const serverDir = path.join(root, 'server');
const clientDir = path.join(root, 'client');
const resultsDir = path.join(__dirname, 'results');
const reveal = process.argv.includes('--reveal');

function loadBundle() {
  const encoded = fs.readFileSync(path.join(__dirname, 'hidden.b64'), 'utf8').trim();
  return JSON.parse(zlib.gunzipSync(Buffer.from(encoded, 'base64')).toString('utf8'));
}

function sha256(file) {
  return crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
}

function checkReadOnlyFiles(manifest) {
  const changed = [];
  for (const [rel, hash] of Object.entries(manifest)) {
    const abs = path.join(root, rel);
    if (!fs.existsSync(abs) || sha256(abs) !== hash) changed.push(rel);
  }
  return changed;
}

function resolveBin(pkgPath, fromDir) {
  return require.resolve(pkgPath, { paths: [fromDir, root] });
}

function runSuite(label, cwd, args) {
  const outFile = path.join(resultsDir, `${label}.json`);
  const logFile = path.join(resultsDir, `${label}.log`);
  if (fs.existsSync(outFile)) fs.unlinkSync(outFile);
  const result = spawnSync(process.execPath, args(outFile), {
    cwd,
    env: { ...process.env, CI: 'true', FORCE_COLOR: '0' },
    encoding: 'utf8',
    maxBuffer: 64 * 1024 * 1024,
  });
  fs.writeFileSync(logFile, `${result.stdout || ''}\n${result.stderr || ''}`);
  if (!fs.existsSync(outFile)) return { error: `the ${label} test runner did not produce results (see ${path.relative(root, logFile)})` };
  return { report: JSON.parse(fs.readFileSync(outFile, 'utf8')) };
}

function collect(report, baseDir) {
  const byFile = new Map();
  for (const file of report.testResults || []) {
    const rel = path.relative(root, path.resolve(baseDir, file.name)).split(path.sep).join('/');
    const tests = (file.assertionResults || []).map((t) => ({
      name: [...(t.ancestorTitles || []), t.title].join(' > '),
      passed: t.status === 'passed',
    }));
    byFile.set(rel, { tests, failureMessage: file.message || '' });
  }
  return byFile;
}

function main() {
  const bundle = loadBundle();
  fs.mkdirSync(resultsDir, { recursive: true });

  const written = [];
  try {
    for (const [rel, content] of Object.entries(bundle.files)) {
      const abs = path.join(root, rel);
      fs.mkdirSync(path.dirname(abs), { recursive: true });
      fs.writeFileSync(abs, content);
      written.push(abs);
    }

    console.log('Running server tests...');
    const server = runSuite('server', serverDir, (out) => [
      resolveBin('jest/bin/jest', serverDir),
      '--runInBand',
      '--json',
      `--outputFile=${out}`,
    ]);
    console.log('Running client tests...');
    const client = runSuite('client', clientDir, (out) => [
      resolveBin('vitest/vitest.mjs', clientDir),
      'run',
      '--reporter=json',
      `--outputFile=${out}`,
    ]);

    const results = new Map();
    const errors = [];
    if (server.error) errors.push(server.error);
    else collect(server.report, serverDir).forEach((v, k) => results.set(k, v));
    if (client.error) errors.push(client.error);
    else collect(client.report, clientDir).forEach((v, k) => results.set(k, v));

    printReport(bundle, results, errors);
  } finally {
    for (const abs of written) {
      if (fs.existsSync(abs)) fs.unlinkSync(abs);
    }
    for (const dir of ['server/tests/__hidden__', 'client/src/__hidden__']) {
      const abs = path.join(root, dir);
      if (fs.existsSync(abs) && fs.readdirSync(abs).length === 0) fs.rmdirSync(abs);
    }
  }
}

function printReport(bundle, results, errors) {
  const visible = { passed: 0, total: 0, lines: [] };
  const hidden = { passed: 0, total: 0, groups: [], lines: [] };

  for (const [file, expected] of Object.entries(bundle.expectedCounts)) {
    const isHidden = file.includes('__hidden__');
    const entry = results.get(file) || { tests: [], failureMessage: 'test file did not run' };
    const passed = entry.tests.filter((t) => t.passed).length;
    const total = Math.max(expected, entry.tests.length);
    const target = isHidden ? hidden : visible;
    target.passed += passed;
    target.total += total;

    const crashed = entry.tests.length < expected;
    if (isHidden) {
      const label = path.basename(file).replace(/\.hidden\.test\.jsx?$/, '');
      hidden.groups.push(`  ${label.padEnd(16)} ${passed}/${total}${crashed ? '  (some tests could not run: the suite crashed)' : ''}`);
      entry.tests.forEach((t) => hidden.lines.push(`  ${t.passed ? 'PASS' : 'FAIL'}  [${label}] ${t.name}`));
    } else {
      if (crashed) visible.lines.push(`  FAIL  ${file}: suite did not run (${firstLine(entry.failureMessage)})`);
      entry.tests.forEach((t) => visible.lines.push(`  ${t.passed ? 'PASS' : 'FAIL'}  ${t.name}`));
    }
  }

  const changed = checkReadOnlyFiles(bundle.readOnly);
  const t = timer.status();
  const score = visible.passed + hidden.passed;
  const total = visible.total + hidden.total;
  const percent = total ? Math.round((score / total) * 100) : 0;

  console.log('\n================ GRADE ================');
  console.log(`Scenario: ${bundle.title}`);
  if (t) {
    console.log(
      `Time: ${timer.formatDuration(t.elapsed)} elapsed of ${t.session.limitMinutes}m${t.over ? '  (over the time limit)' : ''}`,
    );
  } else {
    console.log('Time: no timer running (`npm run timer:start` to time yourself)');
  }

  console.log(`\nVisible tests: ${visible.passed}/${visible.total}`);
  visible.lines.forEach((line) => console.log(line));

  console.log(`\nHidden tests: ${hidden.passed}/${hidden.total}`);
  if (reveal) hidden.lines.forEach((line) => console.log(line));
  else hidden.groups.forEach((line) => console.log(line));

  if (errors.length) {
    console.log('\nRunner problems:');
    errors.forEach((e) => console.log(`  ${e}`));
  }
  if (changed.length) {
    console.log('\nWARNING: read-only files were modified. The real assessment would not accept these changes:');
    changed.forEach((file) => console.log(`  ${file}`));
  }

  console.log(`\nScore: ${score}/${total} (${percent}%)`);
  if (!reveal && hidden.passed < hidden.total) {
    console.log('Tip: hidden tests check the README. Re-read it for edge cases before looking at `--reveal`.');
  }
  console.log('=======================================\n');

  const entry = {
    at: new Date().toISOString(),
    elapsedMs: t ? t.elapsed : null,
    visible: `${visible.passed}/${visible.total}`,
    hidden: `${hidden.passed}/${hidden.total}`,
    percent,
  };
  fs.appendFileSync(path.join(__dirname, 'history.jsonl'), JSON.stringify(entry) + '\n');
}

function firstLine(text) {
  return (text || '').split('\n').find((line) => line.trim()) || 'unknown error';
}

main();
