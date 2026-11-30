# Sagittarius 1.0.12 Release Notes

**Status:** Source candidate; not published to TestPyPI or production PyPI.
Candidate: `candidate/sagittarius-py-v1.0.12-1`.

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
