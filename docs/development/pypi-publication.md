# PyPI Publication Policy

Sagittarius 1.0.11 is published on production PyPI under Apache-2.0. The earlier TestPyPI 1.0.8 candidate remains historical MIT-licensed evidence and is not eligible for production promotion. Treat every package artifact as public source distribution material because the Python wheel and sdist include the embedded Julia backend under `sagittarius/julia/Sagittarius.jl`.

The candidate commit, tag, distribution digests, branch integration, CUDA timing,
and build-once promotion rules are defined by
[`SPEC-GOV-006-release-candidate-governance.md`](../governance/SPEC-GOV-006-release-candidate-governance.md).

## Current Source Candidate

The next source candidate is `1.0.12`, identified by
`candidate/sagittarius-py-v1.0.12-1`. Its [freeze record](release-candidate-1.0.12.md)
and [candidate release notes](release-notes-1.0.12.md) separate local preparation
from the pending canonical build, candidate-bound gates and publication approval.
The manual workflow defaults target this candidate. Published 1.0.11 evidence
and installation guidance remain unchanged until a new release is validated.

Candidate `-1` completed its canonical build but failed the clean-install and
cross-platform gates. Its recorded files and tag remain immutable. The isolated
smoke/runner repair requires a newly frozen source identity and canonical build
before its results can be used for release approval; see the execution follow-up
in the freeze record.

## Required Order

1. Confirm the repository visibility and Apache-2.0 license plan is approved.
2. Create an annotated candidate tag at the approved full commit contained in
   remote `main`, push that tag, and verify its remote target. Then run
   `phase13-candidate-artifact.yml` for that immutable candidate tag. It
   requires the commit to be contained in `main`, checks version/tag/source
   agreement and a clean checkout, then builds wheel and sdist once.
3. Retain its `phase13-candidate-artifact/v1` manifest and canonical files.
4. Run metadata, forbidden-content, complete Python regression, Julia-backed
   parity, clean wheel, uninstall/reinstall, and clean sdist-install checks.
5. Make every downstream job consume or verify the same retained distributions.
6. Publish the exact release candidate to TestPyPI only.
7. Install the TestPyPI candidate into a fresh environment outside the source
   checkout and reconcile the index file digests with the candidate record.
8. Run `sagittarius backend resolve` and the minimal CPU smoke from the installed
   package.
9. Complete the final-candidate cross-platform matrix and real-hardware CUDA
   evidence gates before production PyPI.
10. Promote the exact wheel and sdist whose recorded digests passed the required
    gates; do not rebuild for production publication.
11. Install the pinned version from production PyPI outside the repository and
    retain the post-publication smoke evidence.

The separately reviewed, protected production workflow successfully promoted Sagittarius 1.0.11, reconciled the production file hashes with the canonical manifest, and retained a clean production-index smoke. Every future release must repeat this process with a newly validated canonical candidate.

## Candidate Checkout Failures

The Actions `candidate-tag` input selects an existing remote tag; it does not
create or push one. For a replacement such as
`candidate/sagittarius-py-v1.0.12-2`, merge the repair first, record the approved
full commit and create/push the new annotated tag before starting the canonical
build. Verify it with
`git ls-remote origin 'refs/tags/candidate/sagittarius-py-v1.0.12-2*'`;
the peeled `^{}` target must equal the recorded commit. Preserve the failed
`-1` tag and its files. Merely rerunning the job with a nonexistent tag repeats
the checkout failure.

The canonical workflow defines its evidence directory at job scope. If checkout
or tool setup fails, the final steps can still retain `job-result.json` and
upload evidence. A missing candidate commit is recorded as `null`, rather than
substituting the workflow branch's commit for an unchecked candidate. This
failure record is not a successful candidate build or a canonical manifest.

Before dispatch, validate workflows with `actionlint -shellcheck= -pyflakes=`
(pinned v1.7.12 in fast CI). Job-level `env` cannot use `runner.temp`;
candidate and clean-artifact evidence paths instead append a suffix to
`github.workspace`, naming a sibling directory outside the checkout without
literal `.` or `..` path segments. The upload action rejects those segments;
filesystem resolution or actionlint alone cannot establish upload compatibility.
Fast CI also executes the inline recorders and checks their actual upload
patterns with `@actions/glob` via `scripts/validate_workflow_artifact_paths.cjs`.
This permits failure recording before checkout and avoids contaminating
candidate clean-tree checks. An invalid
workflow cannot run its `always()` steps. If a candidate tag already exists when
another source repair is needed, preserve it and freeze a new candidate after
merging the repair; do not move the old tag.

## Completed 1.0.11 Release Gates

Apache-2.0 1.0.11 passed the canonical candidate, regression, clean-artifact, cross-platform, TestPyPI, CUDA-wheel, and protected production-promotion gates. Published hashes were reconciled against the canonical manifest and a pinned production-index clean install was retained. CUDA remains experimental and must not be described as stable in release materials.

## Historical TestPyPI Evidence

The MIT TestPyPI `1.0.8` evidence is retained as historical release-governance evidence only; it is not a consumer installation path and does not authorize a production upload. It passed the strengthened installed-package CPU smoke, including result-artifact, manifest, shared-result, and `package_resource` backend checks. Retain its versioned evidence artifact with the historical release record, but do not reuse it as evidence for an Apache-2.0 release.

## Manual TestPyPI Workflow

The repository includes `.github/workflows/phase13-testpypi.yml` as a manual workflow protected by the GitHub `testpypi` environment. It downloads and verifies the canonical wheel and sdist instead of rebuilding, publishes those files through OIDC, runs the clean installed-package CPU smoke, and requires TestPyPI file hashes to equal the candidate manifest. It deliberately fails if that version already exists; each candidate must use a new PEP 440 version.

The configured pending publisher must match GitHub owner `Ouyxw`, repository `Sagittarius`, workflow `phase13-testpypi.yml`, project `sagittarius-py`, and environment `testpypi`. No TestPyPI API token is required or should be stored for this path. Each successful run uploads a `phase13-testpypi-<version>` evidence artifact with release identity, distribution hashes, the clean-install diagnostic, TestPyPI CPU result artifact, and TestPyPI file hashes.

## Accidental Upload Prevention

Do not configure production PyPI credentials outside the separately reviewed and protected production workflow. TestPyPI validation must use the test package index and must not imply production release support.
