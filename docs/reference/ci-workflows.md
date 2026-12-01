# CI Workflows

This document defines which GitHub Actions workflows run automatically, which are release gates, and how their evidence should be retained. Keep this page in sync with `.github/workflows/*.yml` when CI triggers or validation scope changes.

## Workflow Tiers

Sagittarius separates day-to-day pull-request validation from release-candidate installation validation. The fast tier should stay short enough for ordinary development, while the release tier intentionally exercises clean installs, JuliaPkg resolution, platform differences, TestPyPI, and optional GPU hardware.

The authoritative candidate identity and build-once promotion requirements live
in [`SPEC-GOV-006-release-candidate-governance.md`](../governance/SPEC-GOV-006-release-candidate-governance.md).
The release workflows now share one manifest-bound candidate distribution set.
The production-promotion workflow was executed for Sagittarius 1.0.11 after every required gate passed; its release record includes production digest reconciliation and a clean production-index smoke. Future releases must repeat the same candidate-bound process.

| Workflow | Trigger | Runs on | Purpose | Expected use |
| :--- | :--- | :--- | :--- | :--- |
| `.github/workflows/pr-fast-ci.yml` | Automatic on pull requests to `dev` and `main`; automatic on direct pushes to `dev` as a fallback; manual on demand | `ubuntu-latest` | Actions syntax/context validation plus fast documentation, metadata, artifact-content, and portable benchmark import checks. | Every feature, documentation, packaging, and CI PR; direct dev pushes are still discouraged but covered. |
| `.github/workflows/phase13-candidate-artifact.yml` | Manual only | `ubuntu-latest` | Validate tag/commit/`main`/version identity, build wheel and sdist once, apply content checks, and record `phase13-candidate-artifact/v1`. | Run first for a frozen candidate; pass its run ID and artifact name to every downstream gate. |
| `.github/workflows/phase13-release-regression.yml` | Manual only | `ubuntu-latest` | Manifest-bound backend-free Python, Julia-backed Python, and native Julia `Pkg.test()` regression. | Run after the canonical build and before external publication gates. |
| `.github/workflows/phase13-clean-artifact.yml` | Automatic on relevant pushes to `main`; manual on demand | `ubuntu-latest` | Automatic branch diagnostic or canonical-candidate clean wheel, sdist, and uninstall/reinstall smoke outside the checkout. | Use the manual canonical path for final-candidate evidence; automatic `main` runs are diagnostics. |
| `.github/workflows/phase13-cross-platform.yml` | Manual only | Linux, macOS, Windows matrix | Release-candidate OS/Python/Julia artifact matrix with uploaded per-row evidence. | Run before marking cross-platform wheel evidence complete. |
| `.github/workflows/phase13-testpypi.yml` | Manual only, protected by the `testpypi` environment | `ubuntu-latest` | Verify and publish the canonical files through OIDC, reconcile TestPyPI hashes, verify a clean install, and retain release evidence. | Run only with a new candidate version after TestPyPI trusted publishing and publication policy are ready. |
| `.github/workflows/phase13-cuda-wheel.yml` | Manual only | Self-hosted Linux CUDA runner | Hardware-backed CUDA wheel smoke and CPU/CUDA parity with retained GPU and smoke-log evidence. | Run only when validating CUDA wheel support on real NVIDIA hardware. |
| `.github/workflows/phase13-production-pypi.yml` | Manual only, protected by the `pypi-production` environment | `ubuntu-latest` | Promote the manifest-verified canonical wheel and sdist through OIDC, reconcile production hashes, and retain a clean production-index smoke. | Run only after every gate for the frozen candidate passes and production approval is granted. |

## Pull Request CI

Ordinary PRs should rely on `pr-fast-ci.yml`. It deliberately avoids JuliaPkg clean-environment release smokes and cross-platform matrix jobs because those can take many minutes per platform. Direct pushes to `dev` also run this workflow as a safety net, but feature work should still enter `dev` through PRs when branch protection is available.

The workflow runs two independent jobs: GitHub Actions validation and Python
fast tests. The Actions job installs pinned `actionlint` v1.7.12 with Go 1.26 and
checks all workflows, including expression-context availability. It also runs
[`validate_workflow_artifact_paths.cjs`](../../scripts/validate_workflow_artifact_paths.cjs)
with Node 20, `@actions/glob` 0.5.0 (the upload-artifact v4 matcher dependency)
and `yaml` 2.8.2 installed under runner temp. Five temporary fixtures execute the
actual candidate/clean status recorders, check success and failure identities,
discover the JSON/nested logs/available manifest using the original unnormalized
upload pattern, and verify evidence does not dirty the candidate checkout.
This is a local matcher/recorder check, not a GitHub upload-service test.
Changes to the validator script also trigger fast CI. The custom
`cuda` self-hosted runner label is declared in
[`actionlint.yaml`](../../.github/actionlint.yaml); changes to this configuration
also trigger fast CI. Optional ShellCheck/Pyflakes integration is disabled;
Actions syntax, expression and context checks remain enabled. Plain YAML parsing
alone does not validate GitHub Actions contexts. The same check can run locally:

```bash
actionlint -shellcheck= -pyflakes=
```

The Python job runs documentation governance validation and the following tests:

```bash
uv run python -m pytest \
  tests/test_installation_docs.py \
  tests/test_artifact_smoke_isolation.py \
  tests/test_documentation_governance.py \
  tests/test_benchmark_artifacts.py \
  tests/test_packaging_artifacts.py::test_python_package_metadata_is_release_ready \
  tests/test_packaging_artifacts.py::test_wheel_metadata_contains_release_fields \
  tests/test_packaging_artifacts.py::test_sdist_contains_readme_license_and_pyproject_metadata \
  tests/test_packaging_artifacts.py::test_wheel_contains_embedded_julia_backend \
  tests/test_packaging_artifacts.py::test_wheel_contains_visualization_package \
  tests/test_packaging_artifacts.py::test_sdist_contains_embedded_julia_backend \
  tests/test_packaging_artifacts.py::test_wheel_excludes_forbidden_release_content \
  tests/test_packaging_artifacts.py::test_sdist_excludes_forbidden_release_content \
  tests/test_packaging_artifacts.py::test_candidate_manifest_records_and_verifies_distributions \
  -q
```

Feature PRs should add targeted tests for the changed subsystem in addition to relying on the automatic fast workflow. For example, Phase 15 sampling work should include sampling, serialization, manifest, and documentation tests in the PR validation notes.

## Release Gate CI

The following workflows are release gates and should not be required for every feature PR:

- `phase13-candidate-artifact.yml`
- `phase13-release-regression.yml`
- `phase13-clean-artifact.yml`
- `phase13-cross-platform.yml`
- `phase13-testpypi.yml`
- `phase13-cuda-wheel.yml`

Run `phase13-candidate-artifact.yml` first with the immutable candidate tag and
expected version. The annotated tag must already be pushed to the repository;
the manual input does not create it. The canonical job defines its evidence
directory before any steps run, allowing final status recording and evidence
upload even if candidate checkout or tool setup fails. Until the candidate
commit is resolved, the failure record leaves it `null`.
Candidate and clean-smoke job-level evidence paths append a suffix to the
allowed `github.workspace` context, naming a sibling directory outside the
checkout without literal `.` or `..` path segments. For example,
`${{ github.workspace }}-phase13-candidate-evidence`.
`runner.temp` is not available in job-level `env`; using it there invalidates
the workflow before any failure-upload step can run. The upload action's glob
matcher rejects literal dot segments even when the operating system resolves
them to an existing directory. Actionlint and filesystem-only checks do not
detect this upload-pattern constraint. Keeping candidate evidence outside the
checkout also preserves the clean-worktree identity check.
Supply its run ID, artifact name, full commit, version, and tag
to the manual regression, clean, matrix, TestPyPI, and CUDA workflows. Every regression job downloads and verifies the same manifest-bound distributions before validation begins.

A branch CUDA run is pre-merge risk screening. It becomes final publication
evidence only when the tested commit and wheel digest are unchanged, the commit
is contained in `main`, and that exact wheel is the production candidate.

## Release-Gate Reuse Requirements

### Installed-package isolation and diagnostics

Wheel, retained-sdist, reinstall and opt-in CUDA smokes create their virtual
environments with the test runner's Python executable. Each venv owns a separate
`julia_env`; the environment builder clears parent JuliaCall/JuliaPkg project,
binary, library and initialization overrides, plus source-checkout overrides.
`SAGITTARIUS_TEST_JULIA_EXE` selects the matrix Julia binary and
`SAGITTARIUS_TEST_JULIA_VERSION` checks the effective version. Package dependency
constraints remain unchanged, so a fresh pip install can resolve a newer
JuliaCall than the source checkout as long as its PythonCall version matches.

The three opted-in CPU installation smokes do not initialize the parent source
backend. A child install, dependency resolve, bridge initialization or simulation
error fails the gate rather than skipping because the parent is unavailable.
Ordinary Julia/GPU test opt-in and skip policies remain unchanged.

Clean and matrix workflows record `host.json` before Julia setup and
`runtime.json` after successful Julia startup. Stage command/result JSON and
stdout/stderr logs live under `smokes/`, including failures. Bridge logs retain
Python/Julia versions, JuliaCall/PythonCall versions, and requested/effective
project paths without dumping the process environment. The Julia 1.10.3 minimum
row uses `ubuntu-24.04`; newer Julia rows retain latest-image coverage. A failed
setup still retains the host record and job summary.

The first 1.0.12 candidate failed these installation gates; see the
[candidate record](../development/release-candidate-1.0.12.md). The isolation
repair and runner change require new candidate-bound matrix evidence.

Canonical identity, build-once reuse, artifact denylist, retained-sdist smoke,
TestPyPI digest reconciliation, and current-gate failure uploads are implemented.
The 1.0.11 production pipeline completed these items. They remain mandatory for every future candidate:

| Gap | Current behavior | Required CI change or evidence |
| :--- | :--- | :--- |
| Final regression evidence | The manifest-bound backend-free Python, Julia-backed Python, and native Julia `Pkg.test()` gates passed for the current canonical candidate. | Rerun them for every new candidate and retain their evidence. |
| Final external evidence | Clean artifact, every declared matrix row, TestPyPI, and real-hardware CUDA gates passed for the current canonical candidate. | Rerun every applicable gate when the candidate commit or distribution digests change. |
| Production digest reconciliation | The protected production workflow compares PyPI JSON hashes with the manifest after upload. | Execute it only for the frozen candidate and retain its evidence artifact. |
| Production promotion | The protected workflow downloads and verifies canonical files; it never rebuilds distributions. | Complete environment approval and the production-index smoke for the frozen candidate. |

Passing an earlier release does not approve a new production distribution set.
Supply-chain hardening should subsequently add
documentation link/build checks, dependency and license review, secret scanning,
SBOM/attestation generation, and immutable action pinning.

## Evidence Retention

For release readiness, retain:

- workflow run URL;
- commit SHA and branch or tag;
- job status for every required matrix row;
- the canonical candidate artifact and its `candidate-manifest.json`;
- unconditional job-result and available log/diagnostic artifacts from failed
  candidate, clean, matrix, TestPyPI, or CUDA gates;
- uploaded `phase13-cross-platform-<os>-py<python>-julia<julia>` artifacts;
- a `phase13-testpypi-<version>` artifact containing commit, ref, run URL, wheel/sdist SHA-256 digests, clean-install diagnostic, installed-package CPU result artifact with schema checks, and TestPyPI JSON file hashes;
- a `phase13-cuda-wheel-<run-id>` artifact containing the GPU name/driver/memory capture, smoke log, commit, ref, run URL, runner OS, validation command, and required opt-in flags when CUDA support is being claimed.

Do not mark the Phase 13 cross-platform matrix gate complete in `docs/development/requirements.md` until every documented matrix row has passed and its evidence is retained.

## Maintenance Rules

- Keep automatic PR workflows fast and deterministic.
- Keep release workflows explicit, auditable, and manually runnable.
- Update `docs/development/status.md`, `docs/development/requirements.md`, and this document when workflow triggers, release gates, or evidence requirements change.
- Do not add `pull_request` triggers to `phase13-cross-platform.yml`, `phase13-testpypi.yml`, or `phase13-cuda-wheel.yml` without a deliberate release-process update.
