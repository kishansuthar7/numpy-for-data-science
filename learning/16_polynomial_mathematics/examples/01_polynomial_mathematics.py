"""Module 16: Polynomial Mathematics and sensor calibration."""

from __future__ import annotations

import numpy as np
from numpy.polynomial import Polynomial


def finite_vector(values: object, name: str) -> np.ndarray:
    """Validate and convert a non-empty, finite, real numeric vector."""
    try:
        array = np.asarray(values)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name} must contain real numeric values.") from exc

    if not np.issubdtype(array.dtype, np.number) or np.issubdtype(
        array.dtype, np.complexfloating
    ):
        raise ValueError(f"{name} must contain real numeric values.")

    if array.ndim != 1 or array.size == 0:
        raise ValueError(f"{name} must be a non-empty one-dimensional array.")

    with np.errstate(over="ignore", invalid="ignore"):
        array = array.astype(np.float64, copy=False)

    if not np.isfinite(array).all():
        raise ValueError(f"{name} must contain finite values.")

    return array


def polynomial_from_coefficients(coefficients: object) -> Polynomial:
    """Construct a Polynomial with ascending coefficient order."""
    return Polynomial(finite_vector(coefficients, "coefficients"))


def fit_polynomial(
    x_values: object,
    y_values: object,
    degree: int,
) -> Polynomial:
    """Fit a polynomial model using validated observations."""
    x = finite_vector(x_values, "x_values")
    y = finite_vector(y_values, "y_values")

    if x.shape != y.shape:
        raise ValueError("Input arrays must have the same shape.")

    if (
        isinstance(degree, (bool, np.bool_))
        or not isinstance(degree, (int, np.integer))
        or degree < 0
    ):
        raise ValueError("degree must be a non-negative integer.")

    if np.unique(x).size < degree + 1:
        raise ValueError("Not enough distinct x values for this degree.")

    return Polynomial.fit(x, y, deg=int(degree))


def calculate_rmse(actual: object, predicted: object) -> float:
    """Calculate root mean squared error."""
    actual_array = finite_vector(actual, "actual")
    predicted_array = finite_vector(predicted, "predicted")

    if actual_array.shape != predicted_array.shape:
        raise ValueError("Input arrays must have the same shape.")

    return float(np.sqrt(np.mean((actual_array - predicted_array) ** 2)))


def main() -> None:
    print("=" * 65)
    print("MODULE 16: POLYNOMIAL MATHEMATICS")
    print("=" * 65)

    # 1. Polynomial representation and evaluation.
    print("\n1. POLYNOMIAL REPRESENTATION")

    p = polynomial_from_coefficients([2.5, 1.8, -0.06])

    print("Polynomial:", p)
    print("Coefficient order: constant, x, x^2")
    print("Value at x=5:", p(5))

    x = np.array([0, 2, 4, 6, 8, 10], dtype=np.float64)
    print("Vectorized evaluation:", p(x))

    # 2. Polynomial arithmetic.
    print("\n2. POLYNOMIAL ARITHMETIC")

    first = Polynomial([1, 2])
    second = Polynomial([3, 4])

    print("Addition:", first + second)
    print("Subtraction:", first - second)
    print("Multiplication:", first * second)

    # 3. Differentiation.
    print("\n3. DIFFERENTIATION")

    derivative = p.deriv()

    print("Original polynomial:", p)
    print("Derivative:", derivative)
    print("Rate of change at x=5:", derivative(5))

    # 4. Integration.
    print("\n4. INTEGRATION")

    antiderivative = p.integ()
    area = antiderivative(10) - antiderivative(0)

    print("Antiderivative:", antiderivative)
    print("Integral from 0 to 10:", area)

    # 5. Roots.
    print("\n5. ROOT FINDING")

    root_model = Polynomial([6, -5, 1])
    roots = root_model.roots()

    print("Polynomial:", root_model)
    print("Roots:", roots)
    print("Values at roots:", root_model(roots))

    # 6. Sensor calibration dataset.
    print("\n6. SENSOR CALIBRATION")

    rng = np.random.default_rng(42)

    sensor_readings = np.linspace(0, 10, 40)
    reference_values = 2.2 + 1.35 * sensor_readings + 0.08 * sensor_readings**2

    observed_values = reference_values + rng.normal(0, 0.15, size=sensor_readings.size)

    linear_model = fit_polynomial(sensor_readings, observed_values, 1)
    quadratic_model = fit_polynomial(sensor_readings, observed_values, 2)

    linear_rmse = calculate_rmse(observed_values, linear_model(sensor_readings))
    quadratic_rmse = calculate_rmse(observed_values, quadratic_model(sensor_readings))

    print("Number of observations:", sensor_readings.size)
    print("Linear model domain:", linear_model.domain)
    print("Quadratic model domain:", quadratic_model.domain)
    print("Linear training RMSE:", round(linear_rmse, 4))
    print("Quadratic training RMSE:", round(quadratic_rmse, 4))

    # 7. Predictions.
    print("\n7. SENSOR PREDICTIONS")

    new_readings = np.array([2.5, 5.0, 7.5])

    print("New sensor readings:", new_readings)
    print("Estimated reference values:", quadratic_model(new_readings))

    outside_reading = np.array([12.0])
    print("Extrapolated estimate:", quadratic_model(outside_reading))

    # 8. Interpretation.
    print("\n8. INTERPRETATION")

    print("The model estimates reference measurements from sensor readings.")
    print("A quadratic model can represent curvature.")
    print("Training RMSE alone cannot establish generalization.")
    print("Validate on held-out data before deployment.")

    print("\nMODULE 16 EXAMPLE COMPLETED")


if __name__ == "__main__":
    main()
