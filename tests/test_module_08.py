from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
MODULE_ROOT = REPOSITORY_ROOT / "learning" / "08_performance_and_numerical_quality"

SCRIPT_CASES = [
    pytest.param(
        MODULE_ROOT / "examples" / "01_performance_and_numerical_quality.py",
        "NUMERICAL QUALITY ANALYSIS COMPLETED",
        id="main-demonstration",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_01.py",
        "Outputs equivalent: True",
        id="exercise-01-benchmarking",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_02.py",
        "Memory comparison",
        id="exercise-02-memory",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_03.py",
        "Precision comparison completed",
        id="exercise-03-precision",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_04.py",
        "Input validation completed",
        id="exercise-04-validation",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_05.py",
        "Shares memory",
        id="exercise-05-memory-layout",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_06.py",
        "Profiling completed",
        id="exercise-06-profiling",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_07.py",
        "Numerical stability checks completed",
        id="exercise-07-stability",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_08.py",
        "DASHBOARD COMPLETED",
        id="exercise-08-integrated-project",
    ),
]


@pytest.mark.parametrize(("script_path", "expected_output"), SCRIPT_CASES)
def test_module_08_script_runs_and_reports_expected_result(
    script_path: Path,
    expected_output: str,
) -> None:
    """Smoke-test each Module 08 Python script in a separate process."""
    result = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=REPOSITORY_ROOT,
        capture_output=True,
        text=True,
        check=False,
        timeout=60,
    )

    assert result.returncode == 0, (
        f"Script failed: {script_path.name}\n"
        f"STDOUT:\n{result.stdout}\n"
        f"STDERR:\n{result.stderr}"
    )
    assert expected_output in result.stdout
