from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
MODULE_ROOT = REPOSITORY_ROOT / "learning" / "05_broadcasting_and_vectorization"

SCRIPT_CASES = [
    pytest.param(
        MODULE_ROOT / "examples" / "01_broadcasting_and_vectorization.py",
        "ANALYSIS COMPLETED",
        id="main-broadcasting-analysis",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_01.py",
        "Product-adjusted sales:",
        id="exercise-01-array-broadcasting",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_02.py",
        "Total revenue: Rs.",
        id="exercise-02-revenue-broadcasting",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_03.py",
        "Are both results equal?",
        id="exercise-03-vectorization",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_04.py",
        "Ufuncs apply optimized element-wise functions",
        id="exercise-04-universal-functions",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_05.py",
        "Result shape:",
        id="exercise-05-matrix-multiplication",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_06.py",
        "Dimensions must match, or at least one dimension must be 1.",
        id="exercise-06-broadcasting-rules",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_07.py",
        "Normalization rescales values.",
        id="exercise-07-normalization-and-standardization",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_08.py",
        "PROJECT COMPLETED",
        id="exercise-08-integrated-project",
    ),
]


@pytest.mark.parametrize(("script_path", "expected_output"), SCRIPT_CASES)
def test_module_05_script_runs_and_reports_expected_result(
    script_path: Path,
    expected_output: str,
) -> None:
    """Smoke-test every Module 05 script in a separate process."""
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
