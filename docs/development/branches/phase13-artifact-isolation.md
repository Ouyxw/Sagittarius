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
