# Phase 13 artifact smoke isolation repair

Status: Implemented and locally verified; new candidate-bound GitHub matrix pending
Merge policy: Retain as development record; durable contracts belong in installation/CI docs.

## Baseline and authorization

- Date: 2026-11-30; branch `main`; clean baseline `f2471ceef4f4606e82489735a724810e86af2ca2`.
- User authorized repair of the analyzed clean-artifact and cross-platform failures.
- Failed candidate `candidate/sagittarius-py-v1.0.12-1` and its canonical build
  `46364125898` remain immutable. Cross-platform failure run: `46368163492`.
- The initial repair handoff excluded committing, publication and replacement
  candidate creation. The user subsequently authorized committing the repair
  and synchronizing it to remote `main`; publication and new candidates remain
  separate steps.

## P0 scope and acceptance

1. Installed wheel/sdist/reinstall processes own their Python and Julia projects,
   even when the test parent has initialized Julia and exported another project.
2. Opted-in installation smokes initialize their own backend and fail on errors;
   parent-checkout availability cannot skip these required gates.
3. Retain install, resolve, bridge-version and simulation/reinstall stage logs,
   including failed commands. Record requested/effective Python and Julia paths.
4. Keep the Julia 1.10.3 minimum row, using Ubuntu 24.04 to avoid the old OpenLibm
   executable-stack conflict on the moving latest image. Record host/Julia data.
5. Backend-free regressions, packaging checks and three real CPU installed-package
   smokes pass. New GitHub five-row execution remains required after re-freezing.

The repair changes tests, workflow diagnostics and docs. SDK physics, solver
implementation, package dependency constraints and public artifact/schema names
are unchanged. CUDA setup remains opt-in; GPU and cross-platform results are not
inferred from local CPU checks. No runtime-library patching is performed.

## Validation log

- Context, failed logs and governing installation/CI contracts reviewed.
- Added child-only environment construction and explicit per-venv Julia projects;
  retained matrix executable selection without inheriting source project/library
  overrides. Parent Python/Julia environment remains untouched.
- Removed parent-source backend markers from the three opted-in CPU install
  smokes. Their own resolve, bridge and simulation failures propagate as errors.
- Added raw per-stage log streaming and command/exit-status records, including
  launch failures and non-UTF8 output. Shared setup also covers opt-in CUDA smoke.
- CI records host/libc before Julia setup and effective version/binary afterward;
  minimum row remains Julia 1.10.3 / Python 3.10, fixed to Ubuntu 24.04.
- Regression tests inspect a real subprocess environment with inherited invalid
  parent overrides, check parent preservation, failed/absent commands and raw logs.

| Validation | Result |
| --- | --- |
| Focused isolation + packaging + installation docs + JuliaPkg + runtime + doc-validator suite | 58 passed, 4 opt-in smokes skipped in the fast run. |
| First real wheel/sdist/reinstall smokes, with invalid parent Julia/project/source overrides | 3 passed, no skips, 529.04 seconds including cold dependency precompilation. |
| Final-source isolation/log regressions and all three real CPU smokes | 7 passed, no skips, 155.67 seconds with warmed dependency caches. |
| Real bridge/runtime records | Child JuliaCall 0.9.37 = PythonCall 0.9.37; Julia 1.11.9; each active project belongs to its child venv. |
| Installed simulation/reinstall artifacts | `package_resource`, two output rows, result-artifact/run-manifest/shared-result v1 checks passed; uninstall confirmed package absence before reinstall. |
| Julia 1.10.3 official binary, SHA-256 checked, on local Ubuntu 24.04 / glibc 2.39 | Startup, LinearAlgebra and sqrt checks passed without changing library flags. Not a GitHub matrix execution. |
| Runtime diagnostic script | Matching-version success, mismatching-version failure and absent-binary failure all retained reports; failed probes do not export a Julia executable. |
| Workflow YAML/diagnostic order and documentation governance | Passed; host record precedes Julia setup, effective-runtime record follows it. |
| SDK/Julia implementations, package dependencies, locks and public schemas | Unchanged. |

The real smoke test parent intentionally exported invalid `PYTHON_JULIACALL_*`,
`PYTHON_JULIAPKG_PROJECT` and source-backend paths; the children selected a real
Julia 1.11.9 executable and their own projects. Tests ran with Python 3.11.15 and
one Julia/BLAS/OpenMP/MKL thread. Logs/JUnit, requested/effective runtime records,
final test-source hashes and the minimum-binary checksum are kept locally under
`/tmp/sagittarius-artifact-isolation-20261130/`. These are temporary diagnostic
materials, not canonical release evidence. No performance comparison is made
between cold and warmed runs.

## Handoff and remaining gates

Retain this record. Review and commit the repair before freezing a replacement
candidate; do not move `candidate/sagittarius-py-v1.0.12-1` or rebuild its files.
Use a new canonical build and bind all applicable regression, clean-install,
five-row matrix, CUDA/service and recurring RC evidence to its identity. This
task does not claim macOS/Windows/Python 3.10 installation validation, real GPU
validation, scientific validation, publication readiness or public performance
approval. Local tests do establish the isolated CPU installation path and the
minimum Julia binary's startup on the stated local OS. The implementation
session changed no commit or tag; the subsequent commit/push handoff was
explicitly authorized by the user. The existing candidate tag remains immutable.

## Canonical checkout failure follow-up — 2026-12-01

- Baseline: clean local `fix/phase13-artifact-isolation` at
  `42531366826312b0f618e3d6805942b7e9dc6674`; remote `main` at
  `609129c5f8f659cf46bb658ed1fd2e5b114d9fab` contains that repair and has an
  identical tree. Remote inspection found candidate `-1` but no `-2` tag.
- The reported canonical run selected nonexistent candidate `-2`; checkout
  failed before directory initialization. The final recorder then lacked
  `EVIDENCE_DIR`, and upload received an empty path.
- Scope: make the canonical job's evidence path available before checkout,
  preserve failure status and an unknown (`null`) candidate commit, and document
  the tag creation/push prerequisite. No numerical, package-content or schema
  changes; no candidate tag is created by this follow-up.
- Acceptance: execute the actual inline recorder without checkout/setup or a
  candidate commit, verify its failure JSON in the configured upload directory,
  and check the resolved-commit success path. Documentation governance must pass.
- Validation: the old inline recorder reproduced the reported `KeyError` and
  absent upload path. Executing the updated recorder in an empty workspace
  passed all three cases: failure before checkout/setup (commit `null`), success
  with a resolved commit, and failure after commit resolution. Each record was
  created inside the configured upload directory. This uses the host Python
  exposed as `python`, matching the runner's preinstalled interpreter path; it
  does not exercise the GitHub upload service. The local report is
  `/tmp/sagittarius-canonical-checkout-failure-20261201/validation.json`.
- Existing documentation suites passed: from `sagittarius_py`,
  `.venv/bin/python -m pytest tests/test_installation_docs.py tests/test_documentation_governance.py -q`
  returned 11 passed. Used the existing venv directly after `uv run` could not
  write its cache in the sandbox. `python3 scripts/validate_documentation.py`,
  workflow YAML parsing and `git diff --check` passed.
- The user subsequently authorized committing this follow-up. Candidate `-2`
  still needs its own recorded freeze and remote tag before CI. No GitHub gate
  or package publication is claimed by these local checks.

## Workflow context validation repair — 2026-12-01

- Baseline: clean `fix/phase13-artifact-isolation` at `11efb075c85354b960428fec3eec0308724891e5`;
  locally fetched `origin/main` at `d3a71a235428cae7d555e2d839f3bb21107661f8`.
  The user initially authorized fixing the invalid workflows without committing.
  The subsequent handoff explicitly authorizes a local commit; push, tag creation
  and publication remain outside this task.
- P0 scope: replace unsupported `runner.temp` expressions in candidate/clean
  job-level `env` with paths based on the allowed `github.workspace` context,
  outside the checkout. Keep pre-checkout failure evidence and clean-tree
  identity validation. Add Actions-aware validation to fast CI and document it.
- Acceptance: actionlint rejects the original context errors and accepts every
  repaired workflow; run the actual failure recorders without checkout, verify
  evidence paths remain outside the source tree, and run existing installation
  documentation/governance checks. No SDK, physics, package dependencies or public
  artifact schemas change. GitHub dispatch/upload and candidate release gates
  still require execution after merge under a new frozen identity.
- Validation: pinned actionlint v1.7.12 reproduced all three original
  unsupported-context errors; all eight repaired workflows pass. Its config
  explicitly accepts the existing `cuda` self-hosted label without suppressing
  expression errors. Fast CI now runs this check as an independent job and
  watches the config file. Optional ShellCheck/Pyflakes checks are outside this
  syntax/context gate.
- Executed the actual inline candidate recorder for failure before checkout
  (commit `null`), success and failure after commit resolution; executed the
  clean recorder before checkout and with a retained manifest. All five cases
  passed, evidence stayed outside the checkout, candidate `git status` stayed
  clean, and the clean manifest copy matched. The local host exposes `python3`
  only, so the harness supplies a temporary `python` symlink to emulate the
  hosted runner's interpreter command. This checks scripts and upload paths,
  not GitHub dispatch or its upload service. Reports and original/repaired lint
  logs are under `/tmp/sagittarius-workflow-context-20261201/`.
- `.venv/bin/python -m pytest tests/test_installation_docs.py
  tests/test_documentation_governance.py tests/test_artifact_smoke_isolation.py -q`
  from `sagittarius_py`: 15 passed. `python3 scripts/validate_documentation.py`
  and `git diff --check` passed. No Julia installation, cross-platform, CUDA or
  publication gate was executed; those remain candidate-bound follow-up work.
- Durable docs updated: CI workflow reference (including correcting `dev`
  trigger names and the current fast-test list), publication runbook,
  requirements and documentation status. Retain this branch-local record.

## Artifact glob compatibility repair — 2026-12-01

- Baseline: clean `fix/phase13-artifact-isolation` at `60cf58e`; locally fetched
  `origin/main` at `1607bcaee9fbd6936bfbe061ed2d95dbc4135ebc`.
  Reported candidate run `46569629426` failed to upload evidence because
  `@actions/glob` rejects literal `..` segments. Earlier validation covered
  filesystem writes and Actions contexts, but not the upload matcher.
- P0 scope: use a suffix on `github.workspace` to name an adjacent evidence
  directory without dot segments, in both candidate and clean-artifact jobs.
  Add a fast-CI regression using the official upload matcher's `@actions/glob`
  dependency and the actual inline failure recorders. Keep pre-checkout failure
  evidence, clean-tree identity checks, schemas and candidate files unchanged.
- Acceptance: reproduce the original matcher error; both repaired evidence
  patterns discover the recorder output and nested logs; candidate success and
  pre-checkout failure retain their identity behavior; the checkout stays clean.
  Run actionlint, existing focused tests and documentation governance. This is
  a local repair; commit/push, tag creation and publication are separate actions.
- Validation: the new checker reproduced the exact literal-dot-segment matcher
  error independently for each original workflow. All five repaired cases pass
  with `@actions/glob` 0.5.0: candidate pre-checkout failure (commit `null`),
  success and post-resolution failure; clean failure and manifest-copy success.
  The original unnormalized upload string discovers status JSON and nested
  logs, plus the available clean manifest, without dirtying the candidate tree.
- Fast CI now runs `scripts/validate_workflow_artifact_paths.cjs` with pinned
  `@actions/glob` 0.5.0 and `yaml` 2.8.2 under runner temp; script changes trigger
  the gate. It emulates the upload action's file discovery, not its remote
  transfer service. Node subprocess checks required local sandbox escalation;
  the fixtures and dependency installs remain under `/tmp`. Negative logs,
  repaired logs and `validation.json` are retained under
  `/tmp/sagittarius-artifact-glob-20261201/`.
- All eight workflows pass actionlint v1.7.12. The existing installation-doc,
  documentation-governance and artifact-isolation pytest suites pass (15 tests).
  Documentation governance and `git diff --check` pass. No numerical, installed
  package, hardware or publication gate is claimed by these local checks.
- Updated CI reference, publication runbook, requirements, documentation status
  and candidate execution follow-up. Preserve this branch record and prior
  candidates; merge and freeze a new identity before new candidate-bound gates.
  The public run/jobs endpoints were unavailable during inspection (API HTTP
  403), so no assertion is made about earlier steps in the reported run.

## 1.0.12 pre-publication documentation — 2026-12-01

- Baseline: clean `fix/phase13-artifact-isolation` at `2421745`; fetched
  `origin/main` and both candidate `-4` / production tags resolve to
  `7963f5cc023e5da2260bd53cd0dc36b153cbd86b`. Both tags are annotated and all
  three package source versions are 1.0.12.
- Authorization: update pre-publication documentation and create a local
  commit. No push, tag change, distribution rebuild or package publication.
- Scope: reconcile release notes, freeze/runbook/roadmap records and the
  installation status with the current candidate; add an evidence record and
  register it in documentation status. Preserve original freeze/failure history.
- Acceptance: record actual public Actions conclusions and TestPyPI index
  hashes, distinguish those observations from archive/test-evidence review,
  leave recurring RC/approval and successful production promotion pending until
  supported, and preserve the frozen candidate/tag/file identity. Run existing
  documentation tests, governance validation and a scoped diff review.
- Progress: release notes, freeze record, runbook and roadmap now identify
  candidate `-4`; added and registered `release-evidence-1.0.12.md`. Corrected
  stale TestPyPI status in the installation guide and limitations page while
  keeping stable production instructions at 1.0.11. Original candidate failures
  and failed candidate-4 regression/production attempts remain referenced.
- Public metadata: canonical `46571926093`, three-job regression `46582485401`,
  clean `46583007407`, five-row matrix `46583046718`, WSL2 CUDA `46583108037` and
  TestPyPI `46594909668` all report success. Production `46607860576` reports
  failure without runner steps. Independently observed TestPyPI file sizes and
  SHA-256 values are recorded. API `head_sha` is distinguished from the input
  checkout identity; actual run inputs/manifests still need evidence review.
- Limits: downloading canonical/TestPyPI/CUDA archives returned HTTP 401. Their
  contents, per-test pass/skip counts, durable archival and direct canonical
  hash reconciliation remain pending, as do candidate-bound RC campaigns and
  production approval/promotion. No new backend, numerical or hardware tests
  were executed. Public metadata snapshots and download outcomes are kept under
  `/tmp/sagittarius-release-preparation-20261201/`; these temporary files are
  not a durable archive of the release artifacts.
- Validation: `python3 scripts/validate_documentation.py` and `git diff --check`
  passed. Existing installation-documentation and documentation-governance tests
  passed (11 tests). A consistency check compared both annotated tags, frozen
  SHA, seven run conclusions, five matrix jobs, three regression jobs and index
  filenames/sizes/hashes with the document. Only docs changed; packaged/runtime,
  workflow and script sources still match candidate 4. Retain this branch record.
- Handoff: the user authorized a local documentation commit. Production remains
  pending; neither tags nor canonical distributions are changed by this commit.
