from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
MODULE_ROOT = REPOSITORY_ROOT / "learning" / "12_numpy_input_and_output"

SCRIPT_CASES = [
    pytest.param(
        MODULE_ROOT / "examples" / "01_numpy_input_and_output.py",
        "NUMPY INPUT AND OUTPUT PIPELINE COMPLETED",
        id="main-retail-io-pipeline",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_01.py",
        "NPY round-trip completed",
        id="exercise-01-npy",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_02.py",
        "CSV input and output completed",
        id="exercise-02-csv",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_03.py",
        "Missing-value CSV parsing completed",
        id="exercise-03-genfromtxt",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_04.py",
        "NPZ archive completed",
        id="exercise-04-npz",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_05.py",
        "NPZ compression completed",
        id="exercise-05-compression",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_06.py",
        "Memory mapping read completed",
        id="exercise-06-memmap-read",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_07.py",
        "Batch writing completed",
        id="exercise-07-memmap-write",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_08.py",
        "Retail data I/O pipeline completed",
        id="exercise-08-integrated-pipeline",
    ),
]


@pytest.mark.parametrize(("script_path", "expected_output"), SCRIPT_CASES)
def test_module_12_script_runs_and_reports_expected_result(
    script_path: Path,
    expected_output: str,
) -> None:
    """Smoke-test each Module 12 script in a separate process."""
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
