"""Exercise 07: Numerical Stability and Safe Calculations."""

import math

import numpy as np


def main() -> None:
    values = np.array([1e16, 1.0, -1e16], dtype=np.float64)

    print("EXERCISE 07: NUMERICAL STABILITY")
    print("-" * 50)
    print("NumPy sum:", np.sum(values))
    print("Accurate math.fsum:", math.fsum(values.tolist()))

    offset_values = 1e12 + np.arange(1000, dtype=np.float64)

    numpy_variance = np.var(offset_values)
    centered_variance = np.mean((offset_values - np.mean(offset_values)) ** 2)
    naive_variance = np.mean(offset_values**2) - np.mean(offset_values) ** 2

    print("\nVariance calculations:")
    print("NumPy variance:", numpy_variance)
    print("Centered two-pass variance:", centered_variance)
    print("Naive E[x^2] - E[x]^2:", naive_variance)

    small_values = np.array([1e-16, 1e-12, 1e-8])

    print("\nDirect logarithm:", np.log(1 + small_values))
    print("Stable log1p:", np.log1p(small_values))
    print("Stable expm1:", np.expm1(small_values))

    numerators = np.array([10.0, 20.0, 30.0])
    denominators = np.array([2.0, 0.0, 5.0])

    safe_division = np.divide(
        numerators,
        denominators,
        out=np.zeros_like(numerators),
        where=denominators != 0,
    )

    print("\nSafe division:", safe_division)
    print("All safe results finite:", np.all(np.isfinite(safe_division)))
    print("Numerical stability checks completed")


if __name__ == "__main__":
    main()
