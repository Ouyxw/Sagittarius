# Sagittarius 1.0.12 Release Notes

**Status:** Pre-publication; TestPyPI workflow passed, production promotion pending.
Candidate: `candidate/sagittarius-py-v1.0.12-4`.
Frozen commit: `7963f5cc023e5da2260bd53cd0dc36b153cbd86b`.
Production tag: `v1.0.12`, pointing to the same frozen commit.

The [pre-publication evidence record](release-evidence-1.0.12.md) links the
successful canonical, regression, clean-install, five-row matrix, CUDA and
TestPyPI workflow runs, plus the observed TestPyPI file hashes. Archive review
and durable retention, recurring RC benchmark evidence, production approval,
exact-file promotion and production-install verification remain open. The
failed production attempt does not establish publication readiness or success.

## Candidate Scope

- Add JSON-only experiment configuration, reproducible basis-state preparation,
  scientific sweep persistence/resumption, and source/wheel experiment recipes.
- Add saved sweep artifact visualization and expanded backend-free plot and
  saved-result checks.
- Add structured benchmark row/suite reporting, supervised runners, explicit
  failures, numerical-reference gates, saved-output audits and retained bounded
  local campaigns. These artifacts do not authorize public performance claims.
- Integrate the released cached CUDA module loading with host accumulation of
  diagonal expectations, preserving source/embedded Julia parity.

## Compatibility and Limitations

Existing result, manifest, shared-result, benchmark, doctor, version-info and
event-taxonomy schema names are unchanged. Experiment configuration,
state preparation, measurement samples and scientific sweep contracts retain
their documented v1 names. CPU remains the default; CUDA remains experimental.
Scientific sweep artifacts are exploratory rather than benchmark evidence.

Version 1.0.11 remains the documented production installation path until the
new candidate completes its own release gates and publication. No 1.0.12
upgrade/install command is advertised before publication. The declared support
matrix and past local benchmark results require candidate-specific validation.

See the [candidate freeze record](release-candidate-1.0.12.md) for scope,
identity, validation boundaries and pending gates, and the
[known limitations](../reference/known-limitations.md) for unsupported cases.

These notes may be updated on `main` without moving the frozen tags or rebuilding
the retained candidate. After successful production promotion, complete the
release date, PyPI links, production hash/install evidence and final status.
