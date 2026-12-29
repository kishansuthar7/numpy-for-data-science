from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
LEARNING_ROOT = REPOSITORY_ROOT / "learning" / "01_fundamentals"

SCRIPT_CASES = [
    pytest.param(
        LEARNING_ROOT / "examples" / "01_python_lists_vs_numpy_arrays.py",
        "Experiment completed successfully.",
        id="main-demonstration",
    ),
    pytest.param(
        LEARNING_ROOT / "exercises" / "exercise_01.py",
        "Element-wise addition: [150 260 370 480]",
        id="exercise-01-list-array-operations",
    ),
    pytest.param(
        LEARNING_ROOT / "exercises" / "exercise_02.py",
        "Converted dtype: int64",
        id="exercise-02-data-types",
    ),
    pytest.param(
        LEARNING_ROOT / "exercises" / "exercise_03.py",
        "Memory verification successful!",
        id="exercise-03-array-properties",
    ),
    pytest.param(
        LEARNING_ROOT / "exercises" / "exercise_04.py",
        "float64   : 1000 x 8 = 8000 bytes",
        id="exercise-04-memory-analysis",
    ),
    pytest.param(
        LEARNING_ROOT / "exercises" / "exercise_05.py",
        "Total revenue: 40210.00",
        id="exercise-05-product-analytics",
    ),
]


@pytest.mark.parametrize(("script_path", "expected_output"), SCRIPT_CASES)
def test_learning_script_runs_and_reports_expected_result(
    script_path: Path,
    expected_output: str,
) -> None:
    """Smoke-test each runnable learning script in its own process."""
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
