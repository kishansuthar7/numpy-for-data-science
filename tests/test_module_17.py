"""Tests for Module 17: Advanced NumPy Operations."""

import importlib.util
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]

EXAMPLE = (
    ROOT
    / "learning"
    / "17_advanced_numpy_operations"
    / "examples"
    / "01_advanced_numpy_operations.py"
)

spec = importlib.util.spec_from_file_location(
    "module_17_example",
    EXAMPLE,
)

if spec is None or spec.loader is None:
    raise ImportError(f"Cannot load module: {EXAMPLE}")

MODULE = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = MODULE
spec.loader.exec_module(MODULE)


def test_rolling_mean():
    result = MODULE.rolling_mean([10, 20, 30, 40, 50], 3)
    np.testing.assert_allclose(result, [20, 30, 40])


def test_rolling_mean_with_window_one():
    result = MODULE.rolling_mean([2, 4, 6], 1)
    np.testing.assert_allclose(result, [2, 4, 6])


def test_rolling_mean_rejects_window_larger_than_input():
    with pytest.raises(ValueError, match="cannot exceed"):
        MODULE.rolling_mean([1, 2], 3)


@pytest.mark.parametrize("window", [0, -1])
def test_rolling_mean_rejects_non_positive_window(window):
    with pytest.raises(ValueError, match="positive integer"):
        MODULE.rolling_mean([1, 2, 3], window)


def test_rolling_mean_rejects_boolean_window():
    with pytest.raises(ValueError, match="positive integer"):
        MODULE.rolling_mean([1, 2, 3], True)


def test_group_aggregation_handles_repeated_ids():
    result = MODULE.aggregate_by_group(
        [10, 20, 30, 40],
        [0, 0, 1, 0],
        2,
    )
    np.testing.assert_allclose(result, [70, 30])


def test_group_aggregation_rejects_shape_mismatch():
    with pytest.raises(ValueError, match="match the values shape"):
        MODULE.aggregate_by_group([10, 20], [0], 2)


def test_group_aggregation_rejects_out_of_range_ids():
    with pytest.raises(ValueError, match="valid group range"):
        MODULE.aggregate_by_group([10, 20], [0, 2], 2)


def test_group_aggregation_rejects_non_integer_ids():
    with pytest.raises(ValueError, match="must contain integers"):
        MODULE.aggregate_by_group([10, 20], [0.0, 1.0], 2)


def test_group_aggregation_rejects_invalid_group_count():
    with pytest.raises(ValueError, match="positive integer"):
        MODULE.aggregate_by_group([10, 20], [0, 1], 0)


def test_top_k_indices_are_sorted_by_descending_score():
    scores = np.array([2.4, 5.1, 3.3, 8.2, 6.4])

    indices = MODULE.top_k_indices(scores, 3)
    selected_scores = scores[indices]

    np.testing.assert_allclose(selected_scores, [8.2, 6.4, 5.1])


def test_top_k_can_return_all_indices():
    scores = np.array([2.0, 5.0, 1.0])

    indices = MODULE.top_k_indices(scores, 3)

    np.testing.assert_allclose(scores[indices], [5.0, 2.0, 1.0])


@pytest.mark.parametrize("k", [0, -1, 4, True])
def test_top_k_rejects_invalid_k(k):
    with pytest.raises(ValueError, match="positive integer"):
        MODULE.top_k_indices([1, 2, 3], k)


def test_top_k_rejects_non_finite_scores():
    with pytest.raises(ValueError, match="finite"):
        MODULE.top_k_indices([1, np.nan, 3], 2)


@pytest.mark.parametrize(
    "values",
    [
        ["1.0", "2.0"],
        [True, False],
        [1 + 2j, 3 + 4j],
    ],
    ids=["numeric-strings", "booleans", "complex-values"],
)
def test_finite_vector_rejects_non_real_numeric_inputs(values):
    with pytest.raises(ValueError, match="real numeric values"):
        MODULE.finite_vector(values, "values")


def test_all_example_and_exercise_scripts_execute():
    module = ROOT / "learning" / "17_advanced_numpy_operations"

    scripts = [
        module / "examples" / "01_advanced_numpy_operations.py",
        *sorted((module / "exercises").glob("exercise_*.py")),
    ]

    assert len(scripts) == 9

    for path in scripts:
        result = subprocess.run(
            [sys.executable, str(path)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
            timeout=30,
        )
        assert result.returncode == 0, (
            f"Script failed: {path.name}\n"
            f"STDOUT:\n{result.stdout}\n"
            f"STDERR:\n{result.stderr}"
        )
