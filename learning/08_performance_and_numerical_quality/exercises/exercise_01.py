"""Exercise 01: Benchmark Python Loops and NumPy Vectorization."""

import math
from collections.abc import Callable
from statistics import median
from time import perf_counter

import numpy as np


def loop_calculation(values: np.ndarray) -> np.ndarray:
    """Calculate value squared plus square root using a loop."""
    result = np.empty(values.shape, dtype=np.float64)

    for index, value in enumerate(values):
        result[index] = float(value) ** 2 + math.sqrt(float(value))

    return result


def vectorized_calculation(values: np.ndarray) -> np.ndarray:
    """Calculate the same expression using NumPy."""
    return values**2 + np.sqrt(values)


def measure_time(
    function: Callable[[np.ndarray], np.ndarray],
    values: np.ndarray,
) -> float:
    """Measure median execution time over repeated runs."""
    function(values)
    durations = []

    for _ in range(5):
        start = perf_counter()
        function(values)
        durations.append(perf_counter() - start)

    return median(durations)


def main() -> None:
    values = np.linspace(1, 100, 50_000, dtype=np.float64)

    loop_result = loop_calculation(values)
    vectorized_result = vectorized_calculation(values)

    loop_time = measure_time(loop_calculation, values)
    vectorized_time = measure_time(vectorized_calculation, values)

    print("EXERCISE 01: PERFORMANCE BENCHMARK")
    print("-" * 50)
    print("Input elements:", values.size)
    print("Outputs equivalent:", np.allclose(loop_result, vectorized_result))
    print(f"Loop median: {loop_time:.6f} seconds")
    print(f"Vectorized median: {vectorized_time:.6f} seconds")

    if vectorized_time > 0:
        print(f"Observed speed ratio: {loop_time / vectorized_time:.2f}x")

    print("Benchmark completed using five measured repetitions.")


if __name__ == "__main__":
    main()
