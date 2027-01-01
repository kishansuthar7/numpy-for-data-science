from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
MODULE_ROOT = REPOSITORY_ROOT / "learning" / "04_statistics_and_mathematics"

SCRIPT_CASES = [
    pytest.param(
        MODULE_ROOT / "examples" / "01_statistical_analysis.py",
        "ANALYSIS COMPLETED",
        id="main-statistical-analysis",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_01.py",
        "Total units sold:",
        id="exercise-01-sum-and-product",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_02.py",
        "Laptop weighted average:",
        id="exercise-02-mean-and-weighted-average",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_03.py",
        "Maximum sales month for each product:",
        id="exercise-03-minimum-and-maximum",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_04.py",
        "Highest sales variation:",
        id="exercise-04-variance-and-standard-deviation",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_05.py",
        "Interquartile range (IQR):",
        id="exercise-05-percentiles-and-quantiles",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_06.py",
        "Cumulative business sales:",
        id="exercise-06-cumulative-operations",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_07.py",
        "Correlation does not establish causation.",
        id="exercise-07-correlation-and-covariance",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_08.py",
        "STATISTICAL ANALYSIS COMPLETED",
        id="exercise-08-integrated-statistical-analysis",
    ),
]


@pytest.mark.parametrize(("script_path", "expected_output"), SCRIPT_CASES)
def test_module_04_script_runs_and_reports_expected_result(
    script_path: Path,
    expected_output: str,
) -> None:
    """Smoke-test every Module 04 script in a separate process."""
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
