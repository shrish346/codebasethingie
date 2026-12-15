// Bundles hidden tests + examiner notes into a scenario's .grader directory and
// records hashes of read-only files. Usage: node build-scenario.js <stagingDir> <scenarioDir>
const crypto = require('crypto');
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');

const [stagingDir, scenarioDir] = process.argv.slice(2).map((p) => path.resolve(p));

function walk(dir, base = dir) {
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const abs = path.join(dir, entry.name);
    if (entry.isDirectory()) return walk(abs, base);
    return [path.relative(base, abs).split(path.sep).join('/')];
  });
}

function countTests(source) {
  return (source.match(/^\s*(test|it)\(/gm) || []).length;
}

function encode(obj) {
  return zlib.gzipSync(Buffer.from(JSON.stringify(obj), 'utf8')).toString('base64');
}

const examiner = JSON.parse(fs.readFileSync(path.join(stagingDir, 'examiner.json'), 'utf8'));

const hiddenFiles = {};
for (const rel of walk(stagingDir).filter((r) => r.includes('__hidden__'))) {
  hiddenFiles[rel] = fs.readFileSync(path.join(stagingDir, rel), 'utf8');
}

const visibleTestFiles = walk(scenarioDir)
  .filter((r) => !r.includes('node_modules') && !r.startsWith('.git/'))
  .filter((r) => /(^|\/)(tests|__tests__)\//.test(r) && /\.test\.jsx?$/.test(r));

const expectedCounts = {};
for (const rel of visibleTestFiles) {
  expectedCounts[rel] = countTests(fs.readFileSync(path.join(scenarioDir, rel), 'utf8'));
}
for (const [rel, source] of Object.entries(hiddenFiles)) {
  expectedCounts[rel] = countTests(source);
}

const readOnlyPaths = walk(scenarioDir)
  .filter((r) => !r.includes('node_modules') && !r.startsWith('.git/'))
  .filter((r) => r === 'README.md' || /^server\/tests\//.test(r) || /^client\/src\/__tests__\//.test(r));

const readOnly = {};
for (const rel of readOnlyPaths) {
  readOnly[rel] = crypto.createHash('sha256').update(fs.readFileSync(path.join(scenarioDir, rel))).digest('hex');
}

const bundle = { title: examiner.title, files: hiddenFiles, expectedCounts, readOnly };
fs.writeFileSync(path.join(scenarioDir, '.grader', 'hidden.b64'), encode(bundle) + '\n');
fs.writeFileSync(path.join(scenarioDir, '.grader', 'examiner.b64'), encode(examiner) + '\n');

const total = Object.values(expectedCounts).reduce((a, b) => a + b, 0);
console.log('expected test counts:', expectedCounts, 'total:', total);
console.log('read-only files:', Object.keys(readOnly));
