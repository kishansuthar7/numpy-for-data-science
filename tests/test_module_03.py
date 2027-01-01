from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
MODULE_ROOT = REPOSITORY_ROOT / "learning" / "03_array_manipulation"

SCRIPT_CASES = [
    pytest.param(
        MODULE_ROOT / "examples" / "01_array_manipulation.py",
        "9. INTEGRATED DATA TRANSFORMATION",
        id="main-demonstration",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_01.py",
        "In-place resize:",
        id="exercise-01-reshape-and-resize",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_02.py",
        "Column-major flatten:",
        id="exercise-02-flatten-and-ravel",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_03.py",
        "Transposed [3, 2, 1]:",
        id="exercise-03-transpose",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_04.py",
        "Result shape:",
        id="exercise-04-concatenation",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_05.py",
        "Stack axis 1 shape:",
        id="exercise-05-stacking",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_06.py",
        "Column split:",
        id="exercise-06-splitting",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_07.py",
        "Restored shape:",
        id="exercise-07-expand-and-squeeze",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_08.py",
        "Backup created:",
        id="exercise-08-integrated-project",
    ),
]


@pytest.mark.parametrize(("script_path", "expected_output"), SCRIPT_CASES)
def test_module_03_script_runs_and_reports_expected_result(
    script_path: Path,
    expected_output: str,
) -> None:
    """Smoke-test every Module 03 script in a separate process."""
    result = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=REPOSITORY_ROOT,
        capture_output=True,
        text=True,
        check=False,
        timeout=30,
    )

    assert result.returncode == 0, (
        f"Script failed: {script_path.name}\n"
        f"STDOUT:\n{result.stdout}\n"
        f"STDERR:\n{result.stderr}"
    )
    assert expected_output in result.stdout
