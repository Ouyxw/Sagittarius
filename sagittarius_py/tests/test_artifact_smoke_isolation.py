"""Regressions for parent-process leakage and release failure evidence."""

import json
import os
from pathlib import Path
import sys

import pytest

from artifact_smoke_support import clean_artifact_env, run_stage


def test_child_discards_parent_bridge_project_and_keeps_requested_julia(monkeypatch, tmp_path):
    inherited = {
        "PYTHON_JULIACALL_EXE": "/parent/julia",
        "PYTHON_JULIACALL_PROJECT": "/parent/project",
        "PYTHON_JULIACALL_BINDIR": "/parent/bin",
        "PYTHON_JULIACALL_LIB": "/parent/libjulia",
        "PYTHON_JULIAPKG_PROJECT": "/shared/project",
        "PYTHON_JULIAPKG_EXE": "/parent/other-julia",
        "PYTHON_JULIAPKG_OFFLINE": "yes",
        "JULIA_PYTHONCALL_EXE": "/parent/python",
        "__JULIA_PYTHONCALL_EMBEDDED_LIBPTR__": "invalid-parent-pointer",
        "JULIA_PROJECT": "/parent/project",
        "JULIA_LOAD_PATH": "/parent/load-path",
        "PYTHONPATH": "/source/checkout",
        "SAGITTARIUS_JULIA_BACKEND_PATH": "/source/backend",
        "JULIA_DEPOT_PATH": "/shared/package-cache",
        "SAGITTARIUS_TEST_JULIA_EXE": sys.executable,
    }
    for key, value in inherited.items():
        monkeypatch.setenv(key, value)
    venv = tmp_path / "child"
    python = venv / "bin" / "python"
    env = clean_artifact_env(venv, python)
    # Test the actual inherited environment visible in a fresh process, and
    # ensure constructing it never changes the already-initialized parent.
    keys = list(inherited) + ["VIRTUAL_ENV"]
    probe = f"import os,json; print(json.dumps({{key: os.environ[key] for key in {keys!r} if key in os.environ}}))"
    completed = run_stage([sys.executable, "-c", probe],
                          cwd=tmp_path, env=env, evidence=tmp_path / "logs", stage="environment")
    child = json.loads(completed.stdout)
    assert child["PYTHON_JULIAPKG_PROJECT"] == str(venv / "julia_env")
    assert child["PYTHON_JULIAPKG_EXE"] == os.path.abspath(sys.executable)
    assert child["JULIA_PYTHONCALL_EXE"] == str(python)
    assert child["VIRTUAL_ENV"] == str(venv)
    assert child["JULIA_DEPOT_PATH"] == "/shared/package-cache"
    for key in ["PYTHON_JULIACALL_PROJECT", "PYTHON_JULIACALL_LIB", "JULIA_PROJECT", "JULIA_LOAD_PATH",
                "PYTHONPATH", "SAGITTARIUS_JULIA_BACKEND_PATH", "__JULIA_PYTHONCALL_EMBEDDED_LIBPTR__",
                "PYTHON_JULIAPKG_OFFLINE"]:
        assert key not in child
    assert all(os.environ[key] == value for key, value in inherited.items())


def test_failed_stage_retains_command_output_and_exit_code(tmp_path):
    with pytest.raises(AssertionError, match="failed-stage failed"):
        run_stage([sys.executable, "-c", "print('bridge mismatch diagnostic'); raise SystemExit(7)"],
                  cwd=tmp_path, env=os.environ.copy(), evidence=tmp_path, stage="failed-stage")
    assert "bridge mismatch diagnostic" in (tmp_path / "failed-stage.log").read_text()
    record = json.loads((tmp_path / "failed-stage.json").read_text())
    assert record["returncode"] == 7
    assert record["command"][0] == sys.executable
    assert "env" not in record


def test_missing_command_retains_launch_failure(tmp_path):
    with pytest.raises(OSError):
        run_stage([str(tmp_path / "missing-executable")], cwd=tmp_path, env=os.environ.copy(),
                  evidence=tmp_path, stage="launch")
    assert json.loads((tmp_path / "launch.json").read_text())["launch_error"]
    assert (tmp_path / "launch.log").is_file()


def test_non_utf8_subprocess_output_is_retained_without_locale_failure(tmp_path):
    result = run_stage([sys.executable, "-c", "import sys; sys.stdout.buffer.write(b'partial\\xffdiagnostic')"],
                       cwd=tmp_path, env=os.environ.copy(), evidence=tmp_path, stage="raw-output")
    assert result.returncode == 0
    assert (tmp_path / "raw-output.log").read_bytes() == b"partial\xffdiagnostic"
    assert "diagnostic" in result.stdout
