// Exercise evidence paths with the same glob dependency as upload-artifact v4.
// No GitHub service or credentials are needed; all fixtures live in a temp tree.
const assert = require('node:assert/strict');
const {execFileSync} = require('node:child_process');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const glob = require('@actions/glob');
const YAML = require('yaml');

const repoRoot = path.resolve(process.argv[2] || path.join(__dirname, '..'));
const specs = [
  ['phase13-candidate-artifact.yml', 'build-candidate', 'Record job result',
    'Upload candidate build evidence', [null, 'success', 'failure']],
  ['phase13-clean-artifact.yml', 'clean-wheel-smoke', 'Record clean-smoke evidence',
    'Upload clean-smoke evidence', ['failure', 'success']],
];
const commit = '0123456789abcdef0123456789abcdef01234567';

function resolveWorkspace(value, workspace) {
  assert.equal(typeof value, 'string');
  const resolved = value.replaceAll('${{ github.workspace }}', workspace);
  assert(!resolved.includes('${{'), `Unresolved evidence expression: ${resolved}`);
  return resolved;
}

async function main() {
  const temp = fs.mkdtempSync(path.join(os.tmpdir(), 'sagittarius-artifact-glob-'));
  let checked = 0;
  try {
    // Hosted Ubuntu has python; provide that command on python3-only hosts too.
    const bin = path.join(temp, 'bin');
    fs.mkdirSync(bin);
    const python = execFileSync('python3', ['-c', 'import sys; print(sys.executable)'], {encoding: 'utf8'}).trim();
    fs.symlinkSync(python, path.join(bin, 'python'));
    for (const [filename, jobId, recorderName, uploadName, cases] of specs) {
      const workflow = YAML.parse(fs.readFileSync(path.join(repoRoot, '.github/workflows', filename), 'utf8'));
      const job = workflow.jobs[jobId];
      const recorder = job.steps.find(step => step.name === recorderName);
      const upload = job.steps.find(step => step.name === uploadName);
      assert.equal(recorder.if, 'always()');
      assert.equal(upload.if, 'always()');
      assert.equal(upload.with.path, '${{ env.EVIDENCE_DIR }}');
      for (const [index, status] of cases.entries()) {
        const workspace = path.join(temp, `${jobId}-${index}`, 'checkout with spaces');
        fs.mkdirSync(workspace, {recursive: true});
        execFileSync('git', ['init', '-q'], {cwd: workspace});
        const evidence = resolveWorkspace(job.env.EVIDENCE_DIR, workspace);
        const relative = path.relative(workspace, evidence);
        assert(relative === '..' || relative.startsWith(`..${path.sep}`) || path.isAbsolute(relative),
          'Evidence must be outside the checkout');
        // Pass the original string, not path.resolve(evidence): normalization
        // here would hide exactly the literal-dot-segment regression we test.
        const matcher = await glob.create(evidence, {
          followSymbolicLinks: true, implicitDescendants: true,
          omitBrokenSymbolicLinks: true, excludeHiddenFiles: true,
        });
        const env = {...process.env, PATH: `${bin}${path.delimiter}${process.env.PATH}`,
          EVIDENCE_DIR: evidence, JOB_STATUS: status || 'failure',
          CANDIDATE_TAG: 'candidate/sagittarius-py-v1.0.12-test',
          CANDIDATE_REF: 'refs/tags/candidate/sagittarius-py-v1.0.12-test',
          GITHUB_SERVER_URL: 'https://github.com', GITHUB_REPOSITORY: 'Ouyxw/Sagittarius',
          GITHUB_RUN_ID: '123'};
        delete env.CANDIDATE_COMMIT;
        if (status !== null) env.CANDIDATE_COMMIT = commit;
        const retainedManifest = path.join(workspace, 'phase13-candidate-dist/candidate-manifest.json');
        if (jobId === 'clean-wheel-smoke' && status === 'success') {
          fs.mkdirSync(path.dirname(retainedManifest));
          fs.writeFileSync(retainedManifest, '{"retained":true}\n');
        }
        const command = recorder.run.replaceAll('${{ inputs.candidate-run-id }}', '123');
        execFileSync('bash', ['-e', '-o', 'pipefail', '-c', command], {cwd: workspace, env});
        const resultFile = path.join(evidence, 'job-result.json');
        const result = JSON.parse(fs.readFileSync(resultFile, 'utf8'));
        assert.equal(result.status, status || 'failure');
        assert.equal(result.commit, status === null ? null : commit);
        const logs = job.env.SAGITTARIUS_RELEASE_EVIDENCE_DIR
          ? resolveWorkspace(job.env.SAGITTARIUS_RELEASE_EVIDENCE_DIR, workspace)
          : path.join(evidence, 'logs');
        assert.equal(path.dirname(path.resolve(logs)), path.resolve(evidence));
        fs.mkdirSync(logs, {recursive: true});
        const log = path.join(logs, 'stage.log');
        fs.writeFileSync(log, 'retained stage diagnostic\n');
        const files = (await matcher.glob()).filter(file => fs.statSync(file).isFile());
        assert(files.includes(resultFile), 'Upload pattern missed job-result.json');
        assert(files.includes(log), 'Upload pattern missed nested stage logs');
        if (jobId === 'clean-wheel-smoke' && status === 'success') {
          const copiedManifest = path.join(evidence, 'candidate-manifest.json');
          assert.equal(fs.readFileSync(copiedManifest, 'utf8'), fs.readFileSync(retainedManifest, 'utf8'));
          assert(files.includes(copiedManifest), 'Upload pattern missed candidate manifest');
        } else {
          assert.equal(execFileSync('git', ['status', '--porcelain', '--untracked-files=all'],
            {cwd: workspace, encoding: 'utf8'}), '', 'Evidence contaminated checkout');
        }
        console.log(`${filename}: ${status === null ? 'before-checkout failure' : status} recording and glob discovery passed`);
        checked++;
      }
    }
    console.log(`Artifact evidence validation passed: ${checked} cases.`);
  } finally {
    fs.rmSync(temp, {recursive: true, force: true});
  }
}

main().catch(error => { console.error(error); process.exitCode = 1; });
