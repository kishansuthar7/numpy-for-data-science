from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
MODULE_ROOT = ROOT / "learning" / "10_missing_data_and_masked_arrays"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)

    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load module: {path}")

    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


EXAMPLE = load_module(
    "module_10_main_example",
    MODULE_ROOT / "examples" / "01_missing_data_and_masked_arrays.py",
)

EXERCISE_02 = load_module(
    "module_10_exercise_02",
    MODULE_ROOT / "exercises" / "exercise_02.py",
)

EXERCISE_04 = load_module(
    "module_10_exercise_04",
    MODULE_ROOT / "exercises" / "exercise_04.py",
)


def test_safe_nanmean_normalizes_infinities_and_preserves_input():
    values = np.array(
        [
            [2.0, np.inf, np.nan],
            [4.0, -np.inf, np.nan],
        ]
    )
    original = values.copy()

    actual = EXAMPLE.safe_nanmean(values, axis=0)
    expected = np.array([3.0, np.nan, np.nan])

    np.testing.assert_allclose(actual, expected, equal_nan=True)
    np.testing.assert_equal(values, original)


def test_median_imputation_normalizes_infinities_and_preserves_empty_column():
    values = np.array(
        [
            [1.0, np.inf, np.nan],
            [3.0, 5.0, np.nan],
            [-np.inf, 7.0, np.nan],
        ]
    )
    original = values.copy()

    imputed, medians = EXAMPLE.median_impute_by_column(values)

    expected_imputed = np.array(
        [
            [1.0, 6.0, np.nan],
            [3.0, 5.0, np.nan],
            [2.0, 7.0, np.nan],
        ]
    )
    expected_medians = np.array([2.0, 6.0, np.nan])

    np.testing.assert_allclose(imputed, expected_imputed, equal_nan=True)
    np.testing.assert_allclose(medians, expected_medians, equal_nan=True)
    np.testing.assert_equal(values, original)


def test_exercise_02_nanmean_uses_the_same_non_finite_policy():
    values = np.array(
        [
            [2.0, np.inf],
            [4.0, -np.inf],
        ]
    )

    actual = EXERCISE_02.safe_nanmean(values, axis=0)
    expected = np.array([3.0, np.nan])

    np.testing.assert_allclose(actual, expected, equal_nan=True)


def test_exercise_04_imputation_uses_the_same_non_finite_policy():
    values = np.array(
        [
            [1.0, np.inf],
            [3.0, 5.0],
            [-np.inf, np.nan],
        ]
    )

    imputed, medians = EXERCISE_04.median_impute_columns(values)

    expected_imputed = np.array(
        [
            [1.0, 5.0],
            [3.0, 5.0],
            [2.0, 5.0],
        ]
    )

    np.testing.assert_allclose(imputed, expected_imputed)
    np.testing.assert_allclose(medians, np.array([2.0, 5.0]))
