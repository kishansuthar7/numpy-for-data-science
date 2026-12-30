from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
MODULE_ROOT = REPOSITORY_ROOT / "learning" / "10_missing_data_and_masked_arrays"

SCRIPT_CASES = [
    pytest.param(
        MODULE_ROOT / "examples" / "01_missing_data_and_masked_arrays.py",
        "MISSING-DATA ANALYSIS COMPLETED",
        id="main-retail-quality-report",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_01.py",
        "Missing-value detection completed",
        id="exercise-01-detection",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_02.py",
        "NaN-aware aggregation completed",
        id="exercise-02-aggregation",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_03.py",
        "Sentinel conversion completed",
        id="exercise-03-sentinels",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_04.py",
        "Median imputation completed",
        id="exercise-04-imputation",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_05.py",
        "Masked-array operations completed",
        id="exercise-05-masked-arrays",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_06.py",
        "Datetime missing-value handling completed",
        id="exercise-06-nat",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_07.py",
        "Completeness report completed",
        id="exercise-07-completeness",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_08.py",
        "Retail missing-data pipeline completed",
        id="exercise-08-integrated-pipeline",
    ),
]


@pytest.mark.parametrize(("script_path", "expected_output"), SCRIPT_CASES)
def test_module_10_script_runs_and_reports_expected_result(
    script_path: Path,
    expected_output: str,
) -> None:
    """Smoke-test each Module 10 script in a separate process."""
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
