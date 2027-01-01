"""Tests for Module 16: Polynomial Mathematics."""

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
    / "16_polynomial_mathematics"
    / "examples"
    / "01_polynomial_mathematics.py"
)

spec = importlib.util.spec_from_file_location("module_16_example", EXAMPLE)

if spec is None or spec.loader is None:
    raise ImportError(f"Cannot load module: {EXAMPLE}")

MODULE = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = MODULE
spec.loader.exec_module(MODULE)


def test_ascending_coefficient_order():
    p = MODULE.polynomial_from_coefficients([2, 3, 4])
    assert p(2) == pytest.approx(24)


def test_vectorized_evaluation():
    p = MODULE.polynomial_from_coefficients([1, 2, 3])
    np.testing.assert_allclose(p(np.array([0, 1, 2])), [1, 6, 17])


def test_polynomial_addition():
    p = MODULE.polynomial_from_coefficients([1, 2])
    q = MODULE.polynomial_from_coefficients([3, 4])
    np.testing.assert_allclose((p + q).coef, [4, 6])


def test_polynomial_derivative():
    p = MODULE.polynomial_from_coefficients([2, 3, 4])
    derivative = p.deriv()

    np.testing.assert_allclose(derivative.coef, [3, 8])
    assert derivative(2) == pytest.approx(19)


def test_polynomial_integration():
    p = MODULE.polynomial_from_coefficients([2, 3])
    anti = p.integ()

    assert anti(4) - anti(1) == pytest.approx(28.5)


def test_polynomial_roots():
    p = MODULE.polynomial_from_coefficients([6, -5, 1])
    np.testing.assert_allclose(p.roots(), [2, 3], atol=1e-10)


def test_quadratic_fitting():
    x = np.linspace(-4, 4, 30)
    y = 2 + 3 * x - 0.5 * x**2

    model = MODULE.fit_polynomial(x, y, 2)

    np.testing.assert_allclose(model(x), y, atol=1e-10)


def test_fitting_rejects_different_shapes():
    with pytest.raises(ValueError, match="same shape"):
        MODULE.fit_polynomial([1, 2, 3], [1, 2], 1)


def test_fitting_rejects_insufficient_distinct_inputs():
    with pytest.raises(ValueError, match="distinct x values"):
        MODULE.fit_polynomial([1, 1, 1], [2, 3, 4], 1)


def test_fitting_rejects_negative_degree():
    with pytest.raises(ValueError, match="non-negative integer"):
        MODULE.fit_polynomial([1, 2, 3], [2, 3, 4], -1)


def test_rmse_calculation():
    result = MODULE.calculate_rmse([3, 5, 7], [2, 5, 9])
    assert result == pytest.approx(np.sqrt(5 / 3))


def test_rmse_rejects_different_shapes():
    with pytest.raises(ValueError, match="same shape"):
        MODULE.calculate_rmse([1, 2, 3], [1, 2])


def test_non_finite_coefficients_rejected():
    with pytest.raises(ValueError, match="finite"):
        MODULE.polynomial_from_coefficients([1, np.inf])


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


def test_all_scripts_execute():
    module = ROOT / "learning" / "16_polynomial_mathematics"

    scripts = [
        module / "examples" / "01_polynomial_mathematics.py",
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
