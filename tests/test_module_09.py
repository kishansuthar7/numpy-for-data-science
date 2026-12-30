from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
MODULE_ROOT = (
    REPOSITORY_ROOT / "learning" / "09_sorting_searching_filtering_and_set_operations"
)

SCRIPT_CASES = [
    pytest.param(
        MODULE_ROOT
        / "examples"
        / "01_sorting_searching_filtering_and_set_operations.py",
        "SORTING AND DATA DISCOVERY COMPLETED",
        id="main-retail-discovery",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_01.py",
        "Sorting exercise completed",
        id="exercise-01-sorting",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_02.py",
        "Filtering exercise completed",
        id="exercise-02-filtering",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_03.py",
        "Ranking exercise completed",
        id="exercise-03-argsort",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_04.py",
        "Top-K selection completed",
        id="exercise-04-argpartition",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_05.py",
        "Searching exercise completed",
        id="exercise-05-searchsorted",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_06.py",
        "Multi-key sorting completed",
        id="exercise-06-lexsort",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_07.py",
        "Frequency analysis completed",
        id="exercise-07-unique",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_08.py",
        "Set operations completed",
        id="exercise-08-set-operations",
    ),
]


@pytest.mark.parametrize(("script_path", "expected_output"), SCRIPT_CASES)
def test_module_09_script_runs_and_reports_expected_result(
    script_path: Path,
    expected_output: str,
) -> None:
    """Smoke-test each Module 09 script in a separate process."""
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
