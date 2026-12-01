# Sagittarius 1.0.12 Pre-Publication Evidence

Date: 2026-12-01
Status: TestPyPI workflow passed; production promotion and release approval remain pending.

This is a pre-publication record, not production release authorization. Public
GitHub run/job/artifact metadata and TestPyPI JSON were inspected on the date
above. Artifact metadata confirms uploads exist, but downloading the archives
through the unauthenticated API returned HTTP 401. Archive contents, individual
test pass/skip counts, manifest reconciliation and durable retention therefore
remain a separate review step. A successful job conclusion alone does not close
that review or the recurring RC benchmark and production approval requirements.

## Frozen Identity

| Field | Value |
| --- | --- |
| Package / intended version | `sagittarius-py` / `1.0.12` |
| Candidate tag | `candidate/sagittarius-py-v1.0.12-4` |
| Frozen commit | `7963f5cc023e5da2260bd53cd0dc36b153cbd86b` |
| Production tag | `v1.0.12`; created, promotion pending |
| Local tag check | Both annotated tags resolve to the frozen commit; it is contained in fetched `origin/main`. |
| Source versions | Python, canonical Julia and embedded Julia all report `1.0.12` in the tagged tree. |

Later release-record commits on `main` do not change this identity. Keep both
tags and the retained distributions unchanged. Production promotion must use the
frozen SHA and canonical files, rather than rebuilding from a documentation commit.

## Canonical Candidate

| Field | Value |
| --- | --- |
| Build run | [46571926093](https://github.com/Ouyxw/Sagittarius/actions/runs/46571926093) — success |
| Distribution artifact | `phase13-candidate-1.0.12-46571926093` |
| Distribution artifact ID | `15449819185` |
| Build evidence artifact | `phase13-candidate-evidence-46571926093` |
| Build evidence artifact ID | `15450647789` |
| Canonical manifest | `candidate-manifest.json` in the artifacts; download, inspect and retain before approval. |

The artifact API listed both artifacts as unexpired. Archive digests shown by
GitHub describe artifact ZIPs, not the wheel/sdist hashes below; they must not be
substituted for distribution SHA-256 values.

## Gate Run Record

Every run below reports the frozen SHA in its public Actions metadata.
`success` means the latest inspected run/job conclusion, not independent review
of every retained test result. The successful regression run used workflow ref
`main` at the same SHA; its three jobs still download and verify candidate files.
The API's `head_sha` identifies the workflow ref, while checkout can select an
input commit or tag. Confirm each run's actual inputs and retained manifests
before concluding that its tested checkout and distributions match candidate 4.

| Gate | Run | Observed result |
| --- | --- | --- |
| Canonical candidate | [46571926093](https://github.com/Ouyxw/Sagittarius/actions/runs/46571926093) | success; build and evidence uploads succeeded |
| Python / Julia regression | [46582485401](https://github.com/Ouyxw/Sagittarius/actions/runs/46582485401) | success; backend-free Python, Julia-backed Python and native Julia jobs all succeeded |
| Clean wheel / sdist / reinstall | [46583007407](https://github.com/Ouyxw/Sagittarius/actions/runs/46583007407) | success; inspect retained smoke logs/results before closing evidence review |
| Cross-platform matrix | [46583046718](https://github.com/Ouyxw/Sagittarius/actions/runs/46583046718) | success; all five declared jobs succeeded |
| CUDA wheel smoke / parity | [46583108037](https://github.com/Ouyxw/Sagittarius/actions/runs/46583108037) | success on `sagittarius-wsl-cuda`; labels `self-hosted`, `linux`, `x64`, `cuda`; detailed GPU/parity evidence review pending |
| TestPyPI upload / install / hashes | [46594909668](https://github.com/Ouyxw/Sagittarius/actions/runs/46594909668) | success; publish, clean install, hash-recording and evidence-upload steps succeeded |
| Production PyPI | [46607860576](https://github.com/Ouyxw/Sagittarius/actions/runs/46607860576) | failure; no runner name, steps or artifacts recorded; operator reported `pypi-production` tag-policy rejection |
| Recurring RC scaling / ablation and affected P1 work | Not supplied | pending candidate-bound campaign/acceptance evidence |

The five matrix jobs all report success: Ubuntu 24.04 / Python 3.10 / Julia
1.10.3; Ubuntu latest / Python 3.11 / Julia 1.11; Ubuntu latest / Python 3.12 /
Julia 1.11; macOS latest / Python 3.11 / Julia 1.11; Windows latest / Python 3.11 /
Julia 1.11. This metadata does not replace their per-row logs and installed-package
artifacts. The operator used WSL2 for CUDA; this is not native Windows CUDA evidence.

Earlier failed candidate-4 regression runs remain part of the record:
[46572798716](https://github.com/Ouyxw/Sagittarius/actions/runs/46572798716),
[46581512929](https://github.com/Ouyxw/Sagittarius/actions/runs/46581512929), and
[46582195045](https://github.com/Ouyxw/Sagittarius/actions/runs/46582195045).
Their causes and logs were not audited in this documentation task. Preserve
them alongside the later successful regression. Older candidate failures remain
in the [freeze history](release-candidate-1.0.12.md).

## TestPyPI Distribution Observation

The [TestPyPI version JSON](https://test.pypi.org/pypi/sagittarius-py/1.0.12/json)
lists exactly these two files, uploaded on 2026-12-01:

| File | Size (bytes) | Index SHA-256 |
| --- | ---: | --- |
| `sagittarius_py-1.0.12-py3-none-any.whl` | 267662 | `8004085118ccdd66f90e59fd98b81c3f7b7423bc59cf6fcded77a60e7401c9bf` |
| `sagittarius_py-1.0.12.tar.gz` | 240402 | `288d92eef797b0bae0780767a839a656221e46d0c1534cb36617e9b9be60c330` |

These are independently observed index values. The successful TestPyPI workflow
includes canonical-manifest reconciliation, but its retained manifest and
`release-evidence.json` must still be downloaded and checked before treating
these values as independently verified canonical distribution digests.

## Evidence to Download and Retain

All artifacts below were listed as unexpired by the inspected API responses.
Retain archives and full workflow logs in durable release storage, recording
their locations and verification results here before approval.

| Run | Listed artifacts |
| --- | --- |
| Canonical | `phase13-candidate-1.0.12-46571926093`; `phase13-candidate-evidence-46571926093` |
| Regression | `phase13-regression-python-backend-free-46582485401`; `phase13-regression-python-julia-46582485401`; `phase13-regression-julia-native-46582485401` |
| Clean | `phase13-clean-artifact-46583007407` |
| Matrix | Five `phase13-cross-platform-<os>-py<python>-julia<julia>` artifacts, one for each row above |
| CUDA | `phase13-cuda-wheel-46583108037` |
| TestPyPI | `phase13-testpypi-1.0.12` — artifact ID `15463805013` |

Inspect candidate identity/version/hash agreement across manifests, required test
execution rather than skips, all matrix rows, and actual GPU/driver/parity/result
diagnostics. Regression artifacts principally contain manifests; retain complete
test logs separately. Canonical files expire after 30 days and canonical build
evidence after 90 days under the workflow configuration. Do not rebuild files
to replace missing retained evidence.

## Remaining Production Work

- Complete archive inspection/retention and canonical-to-index hash reconciliation.
- Retain recurring RC P0 `scaling` / `ablation` acceptance and affected P1 reruns.
- Complete disclosure/claims review and independent production approval; keep
  CUDA experimental and label its WSL2 environment accurately.
- Confirm `pypi-production` permits tag `v1.0.12` with required review controls and
  that the production Trusted Publisher is bound to the reviewed workflow/environment.
- Run exact-file production promotion only after the applicable requirements
  above are complete. Reuse the candidate inputs accepted by TestPyPI and compare
  them with the retained canonical manifest; do not use the TestPyPI run ID as
  the candidate build Run ID.
- After the entire production workflow succeeds, add its run URL, production
  PyPI URLs, index SHA-256 reconciliation, clean-install CPU/schema evidence,
  approval record and actual release date. Only then update release status and
  stable installation guidance. A GitHub Release remains a separately authorized action.

Until these items are completed, production promotion remains pending and this
record makes no production-installation, stable-CUDA or public-performance claim.
