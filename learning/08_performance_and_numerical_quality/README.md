# Module 08: Performance and Numerical Quality

## Overview

This module explores performance benchmarking, memory usage,
floating-point precision, numerical stability, input validation,
and profiling with NumPy.

The practical scenario is a retail analytics system that needs fast
and reliable numerical calculations.

## Learning Objectives

- Benchmark Python loops against NumPy vectorization.
- Understand array memory usage and data types.
- Compare float32 and float64 precision.
- Understand floating-point cancellation and numerical stability.
- Validate array shapes, data types, and values.
- Understand views, copies, and memory layout.
- Profile Python code using cProfile.
- Build a numerical quality dashboard.

## Topics Covered

| Topic | Concepts |
|---|---|
| Benchmarking | perf_counter, repeated timing, median |
| Memory | nbytes, sys.getsizeof, dtype |
| Precision | float32, float64, finfo |
| Numerical Stability | fsum, log1p, expm1 |
| Validation | shape, dtype, NaN, infinity |
| Memory Layout | C-contiguous, F-contiguous, views, copies |
| Profiling | cProfile, pstats |
| Reliability | allclose, isfinite, safe division |

## Project Structure

    08_performance_and_numerical_quality/
    ├── README.md
    ├── examples/
    │   └── 01_performance_and_numerical_quality.py
    └── exercises/
        ├── exercise_01.py through exercise_08.py

## Execution

Run from the repository root:

    .\.venv\Scripts\python.exe learning\08_performance_and_numerical_quality\examples\01_performance_and_numerical_quality.py

## Important Notes

- Benchmark results depend on hardware, software, workload, and data size.
- Compare equivalent operations and verify output equality.
- Use repeated measurements and medians rather than trusting one timing.
- ndarray.nbytes measures element storage, not all Python object overhead.
- float32 uses less memory but has lower precision than float64.
- Floating-point calculations are approximate.
- Use np.isclose and np.allclose for approximate comparisons.
- Use np.log1p(x) when x is very small and log(1 + x) is needed.
- Validate array dimensions and finite values before calculations.
- A benchmark from one machine is not a universal performance claim.

## Transform input contract

The Python-loop and vectorized transformation functions share the same
input contract:

- Input must be a numerical real array.
- Input must contain finite values.
- Values must be non-negative because the transformation includes a
  square-root operation.
- At least one array dimension is required.
- Both implementations preserve the input shape.
- Invalid data types raise `TypeError`.
- Negative and non-finite values raise `ValueError`.

The benchmark repeat count must be a positive integer. Boolean values are
not accepted as repeat counts.

Benchmark timings include the shared input-validation work. They represent
the end-to-end function cost for the supplied workload, not an isolated
measurement of the arithmetic expression alone.
## Practical Project

Retail Numerical Quality Dashboard:

- Validate sales and price inputs.
- Compare loop-based and vectorized revenue calculations.
- Measure execution time.
- Inspect array memory and data types.
- Verify numerical equivalence.
- Calculate store-wise and product-wise revenue.

## Quality Checks

    .\.venv\Scripts\python.exe -m ruff format learning\08_performance_and_numerical_quality tests\test_module_08.py
    .\.venv\Scripts\python.exe -m ruff check learning\08_performance_and_numerical_quality tests\test_module_08.py
    .\.venv\Scripts\python.exe -m pytest -q