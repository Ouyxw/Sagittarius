# Sagittarius 1.0.12 Candidate Freeze

Date: 2026-11-30
Last updated: 2026-12-01
Status: Candidate 4; TestPyPI workflow passed, production promotion and approval pending. Package publication is not authorized by this record.

## Current Candidate Identity

| Field | Value |
| --- | --- |
| Package / Python / canonical Julia / embedded Julia version | `sagittarius-py` / `1.0.12` / `1.0.12` / `1.0.12` |
| Candidate tag | `candidate/sagittarius-py-v1.0.12-4` |
| Frozen commit | `7963f5cc023e5da2260bd53cd0dc36b153cbd86b`, contained in fetched `origin/main` |
| Production tag | Annotated `v1.0.12`, locally verified to resolve to the same commit; promotion pending |
| Canonical build | [46571926093](https://github.com/Ouyxw/Sagittarius/actions/runs/46571926093), reported success |
| Canonical artifact | `phase13-candidate-1.0.12-46571926093` |
| TestPyPI | [46594909668](https://github.com/Ouyxw/Sagittarius/actions/runs/46594909668), reported success; index files independently observed |
| Evidence / remaining work | [Pre-publication record](release-evidence-1.0.12.md); archive review, RC campaigns, approval and successful production promotion remain open |

Candidate 4 includes the installation-isolation, workflow-context and upload-glob
repairs recorded below. Later release-documentation commits do not change the
frozen identity or authorize a rebuild. The following original-freeze sections
retain candidate-1 history; they are not the current candidate selection.

## Original Candidate 1 Source Identity — 2026-11-30

| Field | Value |
| --- | --- |
| Package | `sagittarius-py` |
| Python / canonical Julia / embedded Julia version | `1.0.12` |
| Candidate tag | `candidate/sagittarius-py-v1.0.12-1` |
| Integration baseline | `main`, `c271621800b1622b36786b218a95c63f9294cc45` |
| Frozen commit | The commit targeted by the annotated candidate tag; the tag annotation and generated candidate identity record retain its full SHA. |
| Worktree | Must be clean when the tag is created and the identity check runs. |
| Production tag | Not created; production promotion remains gated. |
| Index availability check | PyPI and TestPyPI version-specific JSON endpoints both returned HTTP 404 on 2026-11-30. |

The user authorized the 1.0.12 candidate freeze, including the release version
configuration and immutable candidate identity. This is distinct from TestPyPI
publication, production approval, a GitHub Release, or performance disclosure.
The candidate commit must be contained in remote `main` before the canonical
build. Do not move the pushed tag. Any changed source or distribution requires a
new candidate identity and applicable validation.

## Scope and Compatibility

- Phase 15 reproducibility: JSON experiment configurations, basis-state
  preparation, resumable scientific sweeps, and executable recipes.
- Phase 19 visualization: persisted sweep artifact extraction/plots and expanded
  backend-free rendering and saved-result regression coverage.
- Phase 16 benchmarks: governed row/suite artifacts, failure handling, bounded
  CPU/CUDA/application runners, offline audits, and retained local evidence.
- CUDA integration: retain the released cached-module loading fixes while using
  one host transfer per diagonal expectation in the original basis order.
- Freeze the merged source with synchronized Python/Julia versions, runtime
  fallback, lockfile project version and manual release workflow defaults.

The original freeze included the reviewed integration baseline above plus
release configuration/documentation; candidate 4 additionally includes the
documented CI repairs. Existing contracts remain
`run-manifest/v1`, `result-artifact/v1`, `shared-result/v1`,
`benchmark-artifact/v1`, `version-info/v1`, `doctor/v2.1`, and
`event-taxonomy/v1`. The candidate also exposes the existing source-development
contracts `experiment-config/v1`, `state-preparation/v1`, `measurement-samples/v1`
and `sweep-artifact/v1`. This freeze changes no required schema fields.

## Original Candidate 1 Local Preparation Checks

| Check | Result |
| --- | --- |
| Version and workflow-default agreement | Passed: all three package versions, runtime fallback and seven workflow defaults identify 1.0.12; the candidate default is `candidate/sagittarius-py-v1.0.12-1`. |
| Lockfile dependency preservation | Passed: only the root project version changed; all third-party package records, markers and hashes are preserved. `uv lock --check --offline` passed. |
| Documentation governance | Passed: `python3 scripts/validate_documentation.py`. |
| Packaging metadata/content, embedded backend parity and twine | Passed in the focused local suite; source and packaged Julia projects match. |
| Installation docs and runtime diagnostics regressions | Focused suite: 54 passed, 4 skipped. Three clean-install/reinstall smokes skipped because local Julia initialization was unavailable; the CUDA wheel smoke skipped because its opt-in flag was absent. No candidate release gate is closed by these skips. |
| Installed and runtime version metadata | Both report 1.0.12 without initializing Julia. |
| Clean checkout, tag/full-SHA identity and remote main containment | Enforced after creating the source commit/tag using `scripts/phase13_candidate_artifact.py identity`; the resulting identity record and tag carry the full SHA. |

The focused suite was
`uv run --locked python -m pytest tests/test_packaging_artifacts.py tests/test_installation_docs.py tests/test_juliapkg_packaging.py tests/test_runtime_hardening.py tests/test_documentation_governance.py -q -rs`.
Local logs, JUnit XML and configuration checks are kept under
`/tmp/sagittarius-freeze-1.0.12/` as temporary handoff material. The annotated tag
retains a concise local-validation summary; canonical CI must retain its own
durable evidence. Source preparation changes no solver implementation or schema
constants, and does not rerun the full numerical suite or historical campaigns.

Local packaging-test builds are disposable diagnostics, not canonical release
files. The earlier [merge verification](branches/main-dev-merge-2026-11-27.md)
and all historical benchmark archives remain evidence for their original
source/runtime identities, not proof that this candidate passed release gates.

## Canonical Build and Remaining Gates

Candidate 4 already has a successful canonical build and TestPyPI run. Reuse
the retained distributions and manifest; the current identity is:

```text
expected-version: 1.0.12
candidate-tag: candidate/sagittarius-py-v1.0.12-4
expected-commit: 7963f5cc023e5da2260bd53cd0dc36b153cbd86b
candidate-run-id: 46571926093
candidate-artifact-name: phase13-candidate-1.0.12-46571926093
```

The build environment is defined by
[`phase13-candidate-artifact.yml`](../../.github/workflows/phase13-candidate-artifact.yml):
GitHub `ubuntu-latest`, Python 3.11 and uv. It builds wheel and sdist once and
records the full commit, tag, versions, filenames, sizes and SHA-256 hashes in
`candidate-manifest.json` (`phase13-candidate-artifact/v1`).

| Gate or artifact | Candidate 4 observation / remaining evidence |
| --- | --- |
| Canonical candidate build, Run ID and artifact name | Run `46571926093` success; artifacts listed; manifest download/review and durable retention pending |
| Wheel / sdist hashes | TestPyPI index SHA-256 values recorded in the evidence page; direct retained-manifest reconciliation pending |
| Full Python / Julia-backed parity / native Julia regression | Run `46582485401` success for all three jobs; full test-log review/retention pending |
| Clean wheel, retained-sdist and uninstall/reinstall smoke | Run `46583007407` success; retained smoke/result review pending |
| Declared OS/Python/Julia matrix | Run `46583046718` success for all five jobs; per-row archive review/retention pending |
| CUDA wheel smoke/parity | Run `46583108037` success on WSL2 runner; detailed hardware/parity/result review pending; CUDA remains experimental |
| RC P0 scaling/ablation campaigns and affected-scope benchmark reruns | Pending candidate-bound evidence; historical local campaigns do not close recurring RC gates |
| TestPyPI upload, index hashes and installed-package CPU smoke | Run `46594909668` success; version JSON inspected; evidence archive review pending |
| Disclosure/claims review and protected production approval | Pending recorded completion for this release |
| Exact-file production promotion, index hashes and production-install smoke | Pending; run `46607860576` failed before runner steps were recorded |

The [evidence record](release-evidence-1.0.12.md) contains exact run links,
artifact names, index digests and the distinction between public API conclusions
and downloaded evidence review. No release gate is closed by a skipped test or
by an unrelated historical run.

Every downstream workflow must use the canonical build Run ID, artifact name,
version, full commit and candidate tag. Retain successful and failed evidence.
Refer to the [publication runbook](pypi-publication.md) and
[candidate governance](../governance/SPEC-GOV-006-release-candidate-governance.md).

## Candidate 1 execution and repair follow-up — 2026-11-30

The canonical build [46364125898](https://github.com/Ouyxw/Sagittarius/actions/runs/46364125898)
retained candidate `-1` at `f2471ceef4f4606e82489735a724810e86af2ca2`:

- Wheel SHA-256: `b41631aeebddcfce9590b172f4bc8d564036754caa7794e0dadc0c4eac11636f`.
- Sdist SHA-256: `ea225ae961e048c1304c64b42a082f3e68be382d0481eff5c874ea9bff42c62a`.
- Clean-artifact: three CPU installation smokes failed at PythonCall initialization.
- Cross-platform [46368163492](https://github.com/Ouyxw/Sagittarius/actions/runs/46368163492):
  Linux Python 3.11/3.12, macOS and Windows each retained 22 passes, three failed
  installation smokes and one CUDA skip. The Ubuntu Python 3.10 / Julia 1.10.3
  row failed in setup at `julia --version` while loading `libopenlibm.so`.

The parent source environment used PythonCall 0.9.35 while new pip environments
resolved JuliaCall independently and inherited the parent's Julia project.
The repair gives child venvs independent projects, retains stage diagnostics,
removes parent-backend gating from opted-in CPU install smokes, and fixes the
minimum-version row to Ubuntu 24.04. See the
[repair workflow](branches/phase13-artifact-isolation.md).

The original identity and local-preparation sections describe candidate 1.
Preserve its failed tag, files, manifests and logs. Candidate 4 is the later
identity used by the current gate record; its workflow successes do not overwrite
candidate-1 failures or constitute production approval.

## Evidence upload follow-up — 2026-12-01

Reported canonical run
[46569629426](https://github.com/Ouyxw/Sagittarius/actions/runs/46569629426)
resolved commit `1607bcaee9fbd6936bfbe061ed2d95dbc4135ebc` but its evidence
upload failed: `@actions/glob` rejects the literal `..` segment in the configured
path. The supplied upload log does not establish whether every preceding build
step passed; preserve any distributions and logs already retained by that run.

The local follow-up replaces candidate and clean-artifact paths with
suffix-based sibling paths and adds actual recorder/glob discovery checks to
fast CI. See the [repair workflow](branches/phase13-artifact-isolation.md).
Local matcher success does not close a GitHub upload or candidate release gate.
Candidate 4 contains that merged repair. Its canonical build is recorded above;
keep all earlier tags and evidence immutable.

## Known Limits

CPU remains the default profile; CUDA is experimental and requires explicit
setup and real NVIDIA hardware. Benchmark RSS supervision currently requires
Linux `/proc`. Local bounded campaigns do not establish physical-model
validation, cross-platform release validation, general scalability or public
performance claims. Scientific sweeps remain separate from governed benchmark
evidence. The [known limitations](../reference/known-limitations.md),
[benchmark plan](../benchmarks/plans/v2.md), and
[published 1.0.11 compatibility matrix](../getting-started/python/compatibility-matrix.md)
remain the detailed boundaries; 1.0.11 gate results are not inherited by 1.0.12.
