from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
MODULE_ROOT = REPOSITORY_ROOT / "learning" / "13_string_and_byte_operations"

SCRIPT_CASES = [
    pytest.param(
        MODULE_ROOT / "examples" / "01_string_and_byte_operations.py",
        "STRING AND BYTE OPERATIONS COMPLETED",
        id="main-retail-text-pipeline",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_01.py",
        "Fixed-width string concepts completed",
        id="exercise-01-fixed-width",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_02.py",
        "Vectorized text cleaning completed",
        id="exercise-02-cleaning",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_03.py",
        "SKU validation completed",
        id="exercise-03-validation",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_04.py",
        "Identifier partition completed",
        id="exercise-04-partition",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_05.py",
        "Variable-width strings completed",
        id="exercise-05-stringdtype",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_06.py",
        "UTF-8 encoding completed",
        id="exercise-06-encoding",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_07.py",
        "String comparison completed",
        id="exercise-07-comparison",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_08.py",
        "Retail text-cleaning pipeline completed",
        id="exercise-08-integrated-pipeline",
    ),
]


@pytest.mark.parametrize(("script_path", "expected_output"), SCRIPT_CASES)
def test_module_13_script_runs_and_reports_expected_result(
    script_path: Path,
    expected_output: str,
) -> None:
    """Smoke-test every Module 13 script in a separate Python process."""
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
