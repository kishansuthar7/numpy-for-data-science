from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
MODULE_ROOT = REPOSITORY_ROOT / "learning" / "11_structured_arrays_and_record_arrays"

SCRIPT_CASES = [
    pytest.param(
        MODULE_ROOT / "examples" / "01_structured_arrays_and_record_arrays.py",
        "STRUCTURED ARRAY ANALYSIS COMPLETED",
        id="main-retail-record-system",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_01.py",
        "Structured dtype creation completed",
        id="exercise-01-structured-dtype",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_02.py",
        "Field access completed",
        id="exercise-02-field-access",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_03.py",
        "Structured filtering completed",
        id="exercise-03-filtering",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_04.py",
        "Structured sorting completed",
        id="exercise-04-sorting",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_05.py",
        "Record-array conversion completed",
        id="exercise-05-recarray",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_06.py",
        "Nested structured dtype completed",
        id="exercise-06-nested-fields",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_07.py",
        "Memory-layout inspection completed",
        id="exercise-07-layout",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_08.py",
        "Structured retail pipeline completed",
        id="exercise-08-integrated-pipeline",
    ),
]


@pytest.mark.parametrize(("script_path", "expected_output"), SCRIPT_CASES)
def test_module_11_script_runs_and_reports_expected_result(
    script_path: Path,
    expected_output: str,
) -> None:
    """Smoke-test each Module 11 script in a separate process."""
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


def test_discount_rate_uses_float64_for_revenue_precision() -> None:
    import importlib.util

    import numpy as np

    example_path = (
        MODULE_ROOT / "examples" / "01_structured_arrays_and_record_arrays.py"
    )
    spec = importlib.util.spec_from_file_location(
        "module_11_example",
        example_path,
    )
    assert spec is not None
    assert spec.loader is not None

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    transactions = module.build_transactions()

    discount_dtype = transactions.dtype.fields["discount_rate"][0]
    assert discount_dtype == np.dtype(np.float64)

    gross = transactions["units"] * transactions["unit_price"]
    net = gross - gross * transactions["discount_rate"]

    expected = np.array(
        [123500.0, 4000.0, 6750.0, 11400.0, 63700.0, 3200.0],
        dtype=np.float64,
    )

    np.testing.assert_allclose(net, expected, rtol=0, atol=1e-9)
