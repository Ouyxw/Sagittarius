# Known Limitations

Sagittarius 1.0.11 is the current stable research SDK release. This page records practical limits and unsupported scenarios so examples, benchmarks, and hardware-facing studies can be interpreted correctly.

The source tree targets candidate `1.0.12-4` (package version `1.0.12`), whose
TestPyPI workflow passed. Its [freeze record](../development/release-candidate-1.0.12.md)
and [pre-publication evidence](../development/release-evidence-1.0.12.md) track
remaining archive review/retention, RC benchmarks, approval and production
promotion. Prior release and local benchmark evidence does not establish
readiness for these new source/package identities.

## API Stability

- Sagittarius 1.0.11 defines the current supported Python SDK and Julia developer API surface. Future incompatible changes require a documented compatibility and versioning decision under [`SPEC-GOV-005-repository-versioning.md`](../governance/SPEC-GOV-005-repository-versioning.md).
- Explicit `GlobalPulse`, `LocalPulseVector`, and `CallablePulse` wrappers are supported, while scalar/list/dict/callable shorthand forms remain backward-compatible. See [`SPEC-API-001-pulse-and-indexing-contract.md`](../api/SPEC-API-001-pulse-and-indexing-contract.md) for the current contract.
- Python atom indices are zero-based and follow `Register.atoms` order. Julia internals are one-based; this boundary is documented in [`SPEC-API-002-python-julia-parity.md`](../api/SPEC-API-002-python-julia-parity.md) and covered by cross-language golden tests.

## Backend and Environment

- The Julia 1.10.3 binary includes an older OpenLibm executable-stack flag that
  newer glibc loaders can reject before Julia starts. Its minimum-version CI
  row is fixed to Ubuntu 24.04; that row does not validate Julia 1.10.3 on all
  newer Linux images. See the [compatibility matrix](../getting-started/python/compatibility-matrix.md).
- Clean-artifact smokes require their installed JuliaCall/PythonCall pair and
  venv-owned Julia project to initialize successfully. Local skipped smokes and
  older source-environment checks do not establish installed-wheel readiness.

- Importing `sagittarius` is designed to stay lightweight, but simulations and pulse compilation require Julia through `juliacall`. A broken Julia/PythonCall environment will prevent backend execution.
- `doctor()` provides structured diagnostics, ABI/toolchain capability summaries, and backend parity-status pointers, but it is not a substitute for hardware-backed numerical parity testing.
- CUDA is the primary GPU development target and is marked experimental. AMDGPU and Metal are planned; they should not be treated as production-equivalent to CUDA. See [`SPEC-BACKEND-001-backends.md`](SPEC-BACKEND-001-backends.md).
- Container images do not guarantee GPU availability. Host drivers, device passthrough, runtime compatibility, and backend package availability must be validated on the running machine.

## Scale and Performance

- The resource-supervised v2 benchmark runners currently require Linux `/proc` for sampled RSS supervision; unsupported platforms retain failed setup rows. This is a benchmark-runner limit, not a new solver-platform restriction.
- Full Hilbert-space simulation scales as `2^N`; practical atom counts are limited by memory, solver cost, and observable collection.
- Blockade-reduced bases can reduce state space substantially, and repeated reduced-basis construction is cached by geometry/blockade metadata. The reduced basis is still an approximation that must be selected and validated against the problem's physical error budget.
- GPU execution paths are still maturing. Sparse pattern reuse, CUDA sparse value-buffer reuse, and CPU/GPU parity tests exist for the CUDA path, but CUDA remains experimental and AMDGPU/Metal are not parity-tested production backends.
- The [P1 GPU campaign](../benchmarks/evidence/p1-gpu-v2-2026-11-27/README.md) closes its bounded eight-scenario local matrix through reduced N=20 (D=17711), including 2x2 geometry and seeded two-node MWIS. Ratios compare matched end-to-end SDK medians on one shared RTX 5070 Ti host after full-grid gates and five measurements per backend. Separate process memory includes initialization/construction/writes; device free/total snapshots are not peaks. This is not isolated hardware performance, device-native observable reduction, general backend support, scientific model/blockade validation, clean-wheel/container validation or public performance approval.
- The [ablation CUDA follow-up](../benchmarks/evidence/p0-ablation-cuda-v2-2026-11-27/README.md) verifies five local chain cases through N=20 against matched CPU ODE trajectories. First-call lazy-import and redundant observable-copy fixes are included; diagonal observables still sum on the host after one transfer per observable. This does not establish device-native observable reductions, general GPU performance or complete P1 GPU coverage.
- The Phase 16 CUDA/MWIS protocol is disabled unless `SAGITTARIUS_ENABLE_GPU_TESTS=1`; it runs only after initialized CUDA doctor diagnostics succeed. Its small CPU/CUDA rows are local diagnostic evidence and do not establish GPU performance, scale limits, or solver quality on another host.
- The retained [Phase 16 closure archive](../benchmarks/evidence/phase16-e171c584e8e67215f1e5fb00f6f908d2e434b10c/README.md) is reviewable local evidence on one RTX 5070 Ti host; it does not relax these CUDA limitations.
- Benchmark results are only meaningful with the exact hardware, `version-info/v1` metadata, backend settings, solver tolerances, and problem configuration used to produce them.
- The [P0–P1 benchmark implementation plan v2](../benchmarks/plans/v2.md) targets 20 atoms with separate dense/Lindblad and reduced/MCWF budgets. [Local scaling evidence](../benchmarks/evidence/p0-scaling-v2-2026-11-26/README.md) now covers all 42 declared CPU scaling configurations through N=20, with independent projected-dense references at N<=8 and same-method tighter-tolerance sensitivity above that size. This verifies the retained reduced configurations, not full-space physical equivalence, host-independent scaling, CUDA, or release/public performance readiness. The MWIS matrix is separately retained below; the bounded open-system campaign now retains reduced N=20 MCWF evidence with resource exclusions and independent interacting-reference gaps; Lindblad density storage still grows as D squared.
- [Local P0 ablation evidence](../benchmarks/evidence/p0-ablation-v2-2026-11-27/README.md) covers 16 targeted CPU paths and 80 eligible batches, including reduced N=20 (D=17711); four full-dimension exclusions and five CUDA skips remain explicit. CPU paths are Python/NumPy/SciPy implementations. Sparse construction currently materializes dense intermediates; supervised memory includes construction and references. N<=8 uses independent dense/projected matvec references; larger checks use analytic transition actions. Full-space and reduced workloads have different dimensions/physics and their timings require that context. Historical H^k*psi batches and v2 fixed normalized H*psi batches cannot be pooled. CUDA ODE is a separate opt-in workload with matched CPU ODE full-grid/configuration gates; each fresh process must pass its first solve before warm/repeated evidence qualifies. GPU snapshots are not peak memory; matched parity does not establish hardware-independent performance or close the complete P1 GPU matrix.
- The [P1 MWIS/UDG archive](../benchmarks/evidence/p1-mwis-v2-2026-11-27/README.md) covers 40 deterministic CPU instances through N=20 (five fixed seeds per size), with independent reduced-model numerical checks, exact PuLP/CBC references and repeated per-instance timing. The .15-duration schedule is a characterization anchor; poor feasible candidates are retained and optimal output is not required. Tiny optimal-state masses have an absolute numerical gate, not a relative-precision guarantee. Five graphs per size do not establish distribution-wide solver quality, asymptotic scaling, quantum advantage or physical/blockade accuracy. AQC SDK time and ILP exact solve time have different guarantees; no speedup follows from their ratio. Python ILP worker memory excludes the native CBC subprocess, whose peak is unavailable. Historical three-tier archives remain unchanged.
- The [P1 solver archive](../benchmarks/evidence/p1-solver-v2-2026-11-27/README.md) completes 39 bounded CPU configurations: 38 meet the 1e-6 accuracy target; the coarse linear-ramp RK4 T/100 case remains under-resolved with five ineligible diagnostic measurements. All 312 saved calls are audited, including failures. Output-grid density is not integration-step refinement. End-to-end SDK timings include construction/collection/manifest and do not isolate Julia integration cost. These three small scenarios do not establish stiff-system support, general solver superiority, physical blockade/model validation, isolated-host performance or release/public-use approval.
- The [P1 observable archive](../benchmarks/evidence/p1-observables-v2-2026-11-27/README.md) covers 52 bounded diagonal-observable CPU cost configurations through reduced N=20 (D=17711), plus 12 small full/reduced state-path fixtures. Duplicate declarations measure output collection, not added physics. SDK timing includes construction/collection/manifest; empty-observable raw state history is a different exposed output policy and no incremental-overhead estimator is supplied. Three-atom decay controls verify observable handling under Lindblad/MCWF but do not close open-system cost/convergence through N=20, general noise support, physical validation or public performance approval.
- Current MCWF `connected_pair_correlation` averages per-trajectory covariance, generally different from covariance constructed from ensemble pair/population means. The observable campaign uses bitstring decay controls where per-trajectory covariance is zero; no general nonlinear ensemble-equivalence claim is established.
- Phase 16 `ParallelSimulation` sweep evidence uses local Julia `Distributed` workers and a deterministic parameter-map kernel. It does not validate multi-node scheduling, MPI/Slurm deployment, or end-to-end physics-solver sweep scalability.
- `experiment-config/v1` reproduces JSON-declared register, pulse, solver, observable, readout, and basis-state inputs only. Python callable pulses, arbitrary complex initial-state vectors, named helper forms, parameter sweeps, and hardware-calibration inputs remain outside this contract. The Python SDK provides all-ground, bitstring, and single-excitation helpers for direct simulation calls; uniform-superposition preparation remains unsupported.
- MCWF results have no final-state sampling payload. Their current manifest readout metadata enumerates nominal full-space bitstrings even for reduced execution; this is not the executed basis or a final probability distribution. Use the solver radius and initial-state basis size for execution provenance. This nominal enumeration also adds full-space metadata memory/storage cost to reduced MCWF calls.
- Raw MCWF trajectory retention scales with observable count, output time samples, and trajectory count. It is opt-in diagnostic data, so plan memory and artifact capacity before enabling it for large ensembles.
- Stored samples require a common finite time axis and the same trajectory count for every observable. `trajectory-data/v1` rejects mismatched shapes, time values, or observable ordering during save/load. Raw samples are intentionally absent from `shared-result/v1`.

## Physics and Numerics

- Sagittarius models idealized Rydberg neutral-atom analog dynamics. It is not a calibrated hardware control stack.
- Units and conventions are documented in [`physics/SPEC-PHYS-001-units.md`](../physics/SPEC-PHYS-001-units.md); users are responsible for supplying parameters in a consistent unit system.
- Open-system Lindblad and MCWF workflows are available, and `open_system_sanity_checks()` covers trace preservation, density-matrix positivity, and MCWF-vs-Lindblad observable agreement for small systems. New open-system assumptions should still be checked against problem-specific reference cases.
- The [P1 open-system local campaign](../benchmarks/evidence/p1-open-system-v2-2026-11-27/README.md) accounts for all 99 frozen rows: 85 pass and 14 resource exclusions remain explicit. All 375 eligible measured SDK calls, 916 first/warm/measured/statistical/correctness results and 63 separate tighter results are retained. Reduced N=20 (Rb=12.4 um, D=907) executes MCWF at 100/500/1000 trajectories with five separate seeds and target-size analytic decay controls. Independent small dense/analytic references, 67 raw-density histories, trace/positivity/coherence, seed uncertainty, runtime/throughput statistics, manifests and all companions pass original/relocated backend-free audits. Full N=20 Lindblad/full-space coverage and independent large interacting references remain open. This is bounded shared-workstation local evidence, separate from scientific validation, recurring RC and public-use approval.
- Current open-system noise is limited to local Markovian Rydberg decay and pure dephasing. Custom Lindblad channels, correlated dephasing, collective decay, stochastic Hamiltonian noise, time-dependent rates, and readout errors are planned or unsupported; see [`SPEC-PHYS-004-noise-models.md`](../physics/SPEC-PHYS-004-noise-models.md).
- Reduced-basis simulations should be cross-checked against dense/full-basis evolution for small systems when introducing new physics assumptions.

## Visualization and Reporting

- Phase 19 visualization helpers are analysis tools, not hardware-calibration controls, numerical verification, or independent performance evidence. They require compatible Python-side result data and do not make unavailable observables or manifest fields available. Helpers that consume Python-side register, pulse, result, or saved-artifact data do not initialize Julia; plotting does not make an unavailable backend result usable.
- Register and geometry views are two-dimensional. Basis and state diagnostics intentionally reject systems above their documented small-system limits rather than attempting unreadable or unsafe plots.
- `sweep-artifact/v1` supports resumable scientific exploration only. Phase 19 can resolve a two-axis artifact's persisted result and manifest links for exploratory plots while retaining failed rows and resumability metadata; it does not execute parameter combinations, provide parallel scheduling, or constitute governed benchmark/verification evidence.
- Figure sidecars and reports preserve available provenance fields, but their classification is descriptive. A `benchmark_evidence` label or an artifact ID does not validate an artifact or authorize a public performance statement.
- Benchmark plotting functions can render ordinary dictionaries for diagnostic use. Before public use, users must validate and retain `benchmark-artifact/v1` evidence and follow the governance documents linked below.

## Data and Reproducibility

- Python `SimulationResult.save()` persists a `result-artifact/v1` envelope with data, metadata, diagnostics, a validated `run-manifest/v1` manifest for SDK-generated simulation results, and an embedded `shared-result/v1` payload. Julia-native result writers should emit the same shared payload shape for cross-language tooling.
- Benchmark scripts now emit `benchmark-artifact/v1` JSON with companion CSV and Markdown tables, runtime/build/backend metadata, process memory usage, and linked run manifests where available. Public performance statements should cite those artifacts, follow [`SPEC-GOV-001-performance-claims.md`](../governance/SPEC-GOV-001-performance-claims.md), and be tracked through [`SPEC-GOV-002-disclosure-control.md`](../governance/SPEC-GOV-002-disclosure-control.md); the benchmark set is still not a complete performance corpus.

## Unsupported or Future Scenarios

- Multi-node Slurm/MPI execution is future work.
- C++ FFI bindings are future work.
- Web dashboards and interactive result explorers are future work.
- Hardware calibration, pulse upload, device scheduling, and experiment execution are outside the current SDK scope.
