from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
MODULE_ROOT = REPOSITORY_ROOT / "learning" / "14_advanced_date_and_time_operations"

SCRIPT_CASES = [
    pytest.param(
        MODULE_ROOT / "examples" / "01_advanced_date_and_time_operations.py",
        "ADVANCED DATE AND TIME ANALYSIS COMPLETED",
        id="main-retail-date-time-pipeline",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_01.py",
        "Datetime64 creation completed",
        id="exercise-01-datetime-units",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_02.py",
        "Date-range generation completed",
        id="exercise-02-date-ranges",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_03.py",
        "Date arithmetic completed",
        id="exercise-03-arithmetic",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_04.py",
        "NaT handling completed",
        id="exercise-04-nat",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_05.py",
        "Timestamp resolution completed",
        id="exercise-05-time-resolution",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_06.py",
        "Business-day calculations completed",
        id="exercise-06-business-days",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_07.py",
        "Monthly aggregation completed",
        id="exercise-07-monthly-aggregation",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_08.py",
        "Retail delivery SLA pipeline completed",
        id="exercise-08-integrated-sla",
    ),
]


@pytest.mark.parametrize(("script_path", "expected_output"), SCRIPT_CASES)
def test_module_14_script_runs_and_reports_expected_result(
    script_path: Path,
    expected_output: str,
) -> None:
    """Smoke-test every Module 14 script in a separate Python process."""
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
