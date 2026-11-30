#!/usr/bin/env python3
"""Record the runner and selected Julia before release artifact smokes."""

import argparse
import json
import os
import platform
from pathlib import Path
import shutil
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--julia", action="store_true")
    args = parser.parse_args()
    expected = os.environ.get("SAGITTARIUS_TEST_JULIA_VERSION")
    report = {
        "python_executable": sys.executable,
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "libc": platform.libc_ver(),
        "expected_julia_version": expected,
    }
    if args.julia:
        exe = shutil.which("julia")
        report["julia_executable"] = exe
        if not exe:
            report["error"] = "Julia executable missing from PATH"
        else:
            command = [exe, "--startup-file=no", "-e", "println(VERSION); println(Sys.BINDIR); println(Sys.MACHINE)"]
            report["command"] = command
            try:
                result = subprocess.run(command, capture_output=True, text=True, timeout=60, check=False)
                report.update(returncode=result.returncode, stdout=result.stdout, stderr=result.stderr)
                lines = result.stdout.strip().splitlines()
                if result.returncode or len(lines) != 3:
                    report["error"] = "Julia startup probe failed"
                else:
                    report.update(julia_version=lines[0], julia_bindir=lines[1], julia_machine=lines[2])
                    if expected and lines[0].split(".")[:len(expected.split("."))] != expected.split("."):
                        report["error"] = "Effective Julia version does not match the matrix request"
            except (OSError, subprocess.TimeoutExpired) as exc:
                report["error"] = str(exc)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, sort_keys=True))
    if "error" in report:
        return 1
    if args.julia and os.environ.get("GITHUB_ENV"):
        with open(os.environ["GITHUB_ENV"], "a", encoding="utf-8") as stream:
            stream.write(f"SAGITTARIUS_TEST_JULIA_EXE={report['julia_executable']}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
