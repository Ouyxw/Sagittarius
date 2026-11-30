"""Isolated subprocess environments and retained logs for release smokes."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


def clean_artifact_env(venv_dir: Path, python: Path) -> dict[str, str]:
    env = os.environ.copy()
    for name in list(env):
        upper = name.upper()
        if upper.startswith(("PYTHON_JULIACALL_", "PYTHON_JULIAPKG_", "JULIA_PYTHONCALL_", "__JULIA_PYTHONCALL_")) or upper in {
            "PYTHONPATH", "PYTHONHOME", "JULIA_PROJECT", "JULIA_LOAD_PATH",
            "SAGITTARIUS_JULIA_BACKEND_PATH",
        }:
            env.pop(name)
    julia = env.get("SAGITTARIUS_TEST_JULIA_EXE") or shutil.which("julia")
    if not julia:
        raise AssertionError("Release smoke requires Julia; set SAGITTARIUS_TEST_JULIA_EXE or put julia on PATH.")
    # Preserve executable symlinks: resolving a venv Python or juliaup shim to
    # its final target can change the interpreter/project selected at startup.
    env["PYTHON_JULIAPKG_EXE"] = os.path.abspath(julia)
    env["PYTHON_JULIAPKG_PROJECT"] = str(venv_dir / "julia_env")
    env["JULIA_PYTHONCALL_EXE"] = str(python)
    env["PYTHON_JULIACALL_STARTUP_FILE"] = "no"
    env["PYTHONNOUSERSITE"] = "1"
    env["VIRTUAL_ENV"] = str(venv_dir)
    env["PATH"] = str(python.parent) + os.pathsep + env.get("PATH", "")
    env["SAGITTARIUS_TEST_PYTHON_VERSION"] = f"{sys.version_info.major}.{sys.version_info.minor}"
    return env


def smoke_evidence_dir(tmp_path: Path, case: str) -> Path:
    root = Path(os.environ.get("SAGITTARIUS_RELEASE_EVIDENCE_DIR", str(tmp_path / "evidence")))
    path = root / case
    path.mkdir(parents=True, exist_ok=True)
    return path


def run_stage(command, *, cwd: Path, env: dict[str, str], evidence: Path, stage: str):
    """Persist successful and failed subprocess output without dumping the env."""
    evidence.mkdir(parents=True, exist_ok=True)
    record = {"command": [str(arg) for arg in command], "cwd": str(cwd), "status": "running"}
    log = evidence / f"{stage}.log"
    result_path = evidence / f"{stage}.json"
    result_path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    try:
        # Stream raw output so partial diagnostics survive interruption and
        # Windows locale decoding cannot discard an otherwise useful log.
        with log.open("wb") as stream:
            completed = subprocess.run(command, cwd=cwd, env=env,
                                       stdout=stream, stderr=subprocess.STDOUT, check=False)
    except OSError as exc:
        record["status"] = "launch_failed"
        record["launch_error"] = str(exc)
        log.write_text(str(exc), encoding="utf-8")
        result_path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        raise
    record["returncode"] = completed.returncode
    record["status"] = "failed" if completed.returncode else "passed"
    completed.stdout = log.read_bytes().decode("utf-8", errors="replace")
    result_path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    if completed.returncode:
        raise AssertionError(f"Release stage {stage} failed ({completed.returncode}); log: {log}\n{completed.stdout}")
    return completed


BRIDGE_PROBE = r'''
import importlib.metadata
import importlib.util
import json
import os
import sys
from pathlib import Path

spec = importlib.util.find_spec("juliacall")
requirements = json.loads((Path(spec.origin).parent / "juliapkg.json").read_text())
report = {
    "python_executable": sys.executable,
    "python_version": sys.version,
    "juliacall_version": importlib.metadata.version("juliacall"),
    "juliapkg_version": importlib.metadata.version("juliapkg"),
    "pythoncall_requirement": requirements["packages"]["PythonCall"]["version"],
    "requested_julia_executable": os.environ["PYTHON_JULIAPKG_EXE"],
    "requested_julia_project": os.environ["PYTHON_JULIAPKG_PROJECT"],
    "expected_julia_version": os.environ.get("SAGITTARIUS_TEST_JULIA_VERSION"),
}
print(json.dumps(report, sort_keys=True), flush=True)
assert f"{sys.version_info.major}.{sys.version_info.minor}" == os.environ["SAGITTARIUS_TEST_PYTHON_VERSION"]
from juliacall import Main as jl
report["julia_version"] = str(jl.seval("string(VERSION)"))
report["pythoncall_version"] = str(jl.seval("string(Base.pkgversion(PythonCall))"))
report["active_julia_project"] = str(jl.seval("Base.active_project()"))
report["julia_bindir"] = str(jl.seval("Sys.BINDIR"))
print(json.dumps(report, sort_keys=True), flush=True)
assert report["pythoncall_version"] == report["juliacall_version"], report
assert Path(report["active_julia_project"]).parent.resolve() == Path(report["requested_julia_project"]).resolve(), report
if report["expected_julia_version"]:
    expected = report["expected_julia_version"].split(".")
    assert report["julia_version"].split(".")[:len(expected)] == expected, report
'''
