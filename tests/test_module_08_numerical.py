from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]

MODULE_PATH = (
    ROOT
    / "learning"
    / "08_performance_and_numerical_quality"
    / "examples"
    / "01_performance_and_numerical_quality.py"
)

spec = importlib.util.spec_from_file_location("module_08_numerical", MODULE_PATH)

if spec is None or spec.loader is None:
    raise ImportError(f"Cannot load Module 08: {MODULE_PATH}")

MODULE = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = MODULE
spec.loader.exec_module(MODULE)

TRANSFORMS = [
    MODULE.python_loop_transform,
    MODULE.vectorized_transform,
]


def test_transforms_match_and_preserve_multidimensional_shape() -> None:
    values = np.array(
        [
            [0.0, 1.0, 4.0],
            [9.0, 16.0, 25.0],
        ],
        dtype=np.float64,
    )

    expected = values * 1.25 + np.sqrt(values)

    for transform in TRANSFORMS:
        actual = transform(values)

        assert actual.shape == values.shape
        assert actual.dtype == np.float64
        np.testing.assert_allclose(actual, expected)


@pytest.mark.parametrize("transform", TRANSFORMS)
def test_transforms_reject_negative_values(transform) -> None:
    values = np.array([1.0, -1.0, 4.0])

    with pytest.raises(ValueError, match="non-negative"):
        transform(values)


@pytest.mark.parametrize("transform", TRANSFORMS)
@pytest.mark.parametrize("invalid_value", [np.nan, np.inf, -np.inf])
def test_transforms_reject_non_finite_values(transform, invalid_value) -> None:
    values = np.array([1.0, invalid_value, 4.0])

    with pytest.raises(ValueError, match="finite"):
        transform(values)


@pytest.mark.parametrize("transform", TRANSFORMS)
@pytest.mark.parametrize(
    "values",
    [
        np.array(["1.0", "2.0"]),
        np.array([1.0 + 2.0j, 3.0 + 0.0j]),
    ],
)
def test_transforms_reject_non_real_numeric_types(transform, values) -> None:
    with pytest.raises(TypeError, match="real numeric"):
        transform(values)


@pytest.mark.parametrize("repeats", [0, -1, 1.5, True, np.bool_(False)])
def test_benchmark_rejects_invalid_repeat_counts(repeats) -> None:
    with pytest.raises(ValueError, match="positive integer"):
        MODULE.benchmark(
            lambda values: values * 2,
            np.array([1.0, 2.0]),
            repeats=repeats,
        )


def test_benchmark_accepts_numpy_integer_repeat_count() -> None:
    duration = MODULE.benchmark(
        lambda values: values * 2,
        np.array([1.0, 2.0]),
        repeats=np.int64(2),
    )

    assert np.isfinite(duration)
    assert duration >= 0
