"""Module 08: Performance and Numerical Quality.

Scenario:
A retail analytics system must calculate revenue efficiently while
preserving numerical accuracy and validating incoming data.
"""

import cProfile
import io
import math
import pstats
import sys
from collections.abc import Callable
from statistics import median
from time import perf_counter

import numpy as np


def _validate_transform_values(values: np.ndarray) -> np.ndarray:
    """Validate real, finite, non-negative numerical transform inputs."""
    array = np.asarray(values)

    if array.ndim == 0:
        raise ValueError("Transform inputs must have at least one dimension.")

    if not np.issubdtype(array.dtype, np.number) or np.issubdtype(
        array.dtype, np.complexfloating
    ):
        raise TypeError("Transform inputs must contain real numeric values.")

    array = array.astype(np.float64, copy=False)

    if not np.isfinite(array).all():
        raise ValueError("Transform inputs must contain only finite values.")

    if np.any(array < 0):
        raise ValueError("Transform inputs must be non-negative.")

    return array


def python_loop_transform(values: np.ndarray) -> np.ndarray:
    """Apply a validated numerical transformation using a Python loop."""
    validated_values = _validate_transform_values(values)
    result = np.empty(validated_values.shape, dtype=np.float64)

    for index, value in np.ndenumerate(validated_values):
        result[index] = float(value) * 1.25 + math.sqrt(float(value))

    return result


def vectorized_transform(values: np.ndarray) -> np.ndarray:
    """Apply the validated numerical transformation using NumPy."""
    validated_values = _validate_transform_values(values)
    return validated_values * 1.25 + np.sqrt(validated_values)


def benchmark(
    function: Callable[[np.ndarray], np.ndarray],
    values: np.ndarray,
    repeats: int = 5,
) -> float:
    """Return median execution time after validating the repeat count."""
    if (
        isinstance(repeats, (bool, np.bool_))
        or not isinstance(repeats, (int, np.integer))
        or repeats < 1
    ):
        raise ValueError("repeats must be a positive integer.")

    function(values)
    durations = []

    for _ in range(repeats):
        start = perf_counter()
        function(values)
        durations.append(perf_counter() - start)

    return median(durations)


def validate_sales_inputs(
    sales: np.ndarray,
    prices: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """Validate retail sales and price arrays."""
    sales_array = np.asarray(sales)
    prices_array = np.asarray(prices)

    if sales_array.ndim != 2 or sales_array.size == 0:
        raise ValueError("Sales must be a non-empty two-dimensional array.")
    if prices_array.ndim != 1 or prices_array.size == 0:
        raise ValueError("Prices must be a non-empty one-dimensional array.")
    if sales_array.shape[0] != prices_array.size:
        raise ValueError("Price count must match the product rows.")

    for name, array in (("Sales", sales_array), ("Prices", prices_array)):
        if not np.issubdtype(array.dtype, np.number):
            raise ValueError(f"{name} must contain numeric values.")
        if np.issubdtype(array.dtype, np.complexfloating):
            raise ValueError(f"{name} must contain real values.")

    sales_array = sales_array.astype(np.float64)
    prices_array = prices_array.astype(np.float64)

    if not np.all(np.isfinite(sales_array)):
        raise ValueError("Sales must contain only finite values.")
    if not np.all(np.isfinite(prices_array)):
        raise ValueError("Prices must contain only finite values.")
    if np.any(sales_array < 0):
        raise ValueError("Sales quantities cannot be negative.")
    if np.any(prices_array <= 0):
        raise ValueError("Prices must be positive.")

    return sales_array, prices_array


def profile_workload(values: np.ndarray) -> float:
    """Run a small numerical workload for profiling."""
    transformed = np.sqrt(values + 1) / (values + 2)
    return float(np.sum(transformed))


def main() -> None:
    print("=" * 65)
    print("             PERFORMANCE AND NUMERICAL QUALITY")
    print("=" * 65)

    print("\n1. PYTHON LOOP VS NUMPY VECTORIZATION")
    benchmark_values = np.linspace(1, 500, 100_000, dtype=np.float64)

    loop_output = python_loop_transform(benchmark_values)
    vectorized_output = vectorized_transform(benchmark_values)

    print("Input elements:", benchmark_values.size)
    print("Outputs equivalent:", np.allclose(loop_output, vectorized_output))

    loop_seconds = benchmark(python_loop_transform, benchmark_values)
    vectorized_seconds = benchmark(vectorized_transform, benchmark_values)

    print(f"Python loop median: {loop_seconds:.6f} seconds")
    print(f"NumPy median: {vectorized_seconds:.6f} seconds")

    if vectorized_seconds > 0:
        print(f"Observed speed ratio: {loop_seconds / vectorized_seconds:.2f}x")

    print("Timings are local measurements, not universal claims.")

    print("\n2. MEMORY USAGE AND DTYPES")
    values64 = np.linspace(0, 1, 100_000, dtype=np.float64)
    values32 = values64.astype(np.float32)
    python_values = values64.tolist()

    python_list_bytes = sys.getsizeof(python_values) + sum(
        sys.getsizeof(value) for value in python_values
    )

    print("float64 array bytes:", values64.nbytes)
    print("float32 array bytes:", values32.nbytes)
    print("Estimated Python list bytes:", python_list_bytes)
    print("float64 dtype:", values64.dtype)
    print("float32 dtype:", values32.dtype)

    print("\n3. FLOATING-POINT PRECISION")
    cancellation_values = np.array([1e8, 1.0, -1e8], dtype=np.float32)

    print("float32 sum:", np.sum(cancellation_values))
    print(
        "float64 accumulator:",
        np.sum(cancellation_values, dtype=np.float64),
    )
    print("float32 machine epsilon:", np.finfo(np.float32).eps)
    print("float64 machine epsilon:", np.finfo(np.float64).eps)

    result = 0.1 + 0.2
    print("0.1 + 0.2:", result)
    print("Approximately equal to 0.3:", np.isclose(result, 0.3))

    print("\n4. INPUT VALIDATION")
    sales = np.array(
        [
            [120, 135, 150, 145, 160, 180],
            [200, 220, 210, 250, 260, 280],
            [150, 160, 170, 180, 190, 210],
            [80, 90, 85, 100, 110, 120],
        ]
    )
    prices = np.array([65000, 800, 2500, 12000])

    validated_sales, validated_prices = validate_sales_inputs(sales, prices)

    print("Validated sales shape:", validated_sales.shape)
    print("Validated prices shape:", validated_prices.shape)
    print("Sales dtype:", validated_sales.dtype)
    print("All sales finite:", np.all(np.isfinite(validated_sales)))

    print("\n5. MEMORY LAYOUT, VIEWS AND COPIES")
    matrix = np.arange(1, 13, dtype=np.float64).reshape(3, 4)
    transposed = matrix.T
    contiguous_copy = np.ascontiguousarray(transposed)
    view = matrix[:, 1:3]
    independent_copy = view.copy()

    print("Matrix C-contiguous:", matrix.flags.c_contiguous)
    print("Matrix F-contiguous:", matrix.flags.f_contiguous)
    print("Transpose C-contiguous:", transposed.flags.c_contiguous)
    print("Transpose F-contiguous:", transposed.flags.f_contiguous)
    print("Contiguous copy C-contiguous:", contiguous_copy.flags.c_contiguous)
    print("View shares memory:", np.shares_memory(view, matrix))
    print("Copy shares memory:", np.shares_memory(independent_copy, matrix))

    print("\n6. PROFILING WITH CPROFILE")
    profiler = cProfile.Profile()
    profiler.enable()

    for _ in range(500):
        profile_workload(values64)

    profiler.disable()

    profile_output = io.StringIO()
    pstats.Stats(profiler, stream=profile_output).sort_stats("cumulative").print_stats(
        5
    )

    print("Profiling completed. Top function statistics:")
    print(profile_output.getvalue())

    print("\n7. NUMERICAL STABILITY")
    small_values = np.array([1e-16, 1e-12, 1e-8], dtype=np.float64)

    print("Direct log:", np.log(1 + small_values))
    print("Stable log1p:", np.log1p(small_values))
    print("Stable results finite:", np.all(np.isfinite(np.log1p(small_values))))

    print("\n8. RETAIL REVENUE QUALITY CHECK")
    revenue = validated_sales * validated_prices[:, np.newaxis]

    print("Revenue matrix shape:", revenue.shape)
    print("Total units:", np.sum(validated_sales))
    print(f"Total revenue: Rs. {np.sum(revenue):,.2f}")
    print("Revenue finite:", np.all(np.isfinite(revenue)))

    print("\n" + "=" * 65)
    print("NUMERICAL QUALITY ANALYSIS COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    main()
