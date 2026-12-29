# 01. Python Lists vs NumPy Arrays

## Objective

Understand how Python lists and NumPy arrays differ in their data model,
memory use, arithmetic behaviour, and performance on numerical workloads.

## Real-world scenario

A retail business needs to calculate revenue from product quantities and unit
prices. This module implements the same calculation with Python lists and
NumPy arrays, then compares memory use and execution time on a larger workload.

## Concepts covered

- Python lists and references to Python objects
- NumPy `ndarray` and homogeneous numeric dtypes
- Type promotion for mixed numeric values
- List concatenation/repetition versus array arithmetic
- `ndim`, `shape`, `size`, `dtype`, `itemsize`, and `nbytes`
- C-contiguous arrays
- Approximate memory accounting with `sys.getsizeof`
- Vectorized element-wise operations
- Repeatable timing with `timeit`

## Files

| File | Purpose |
|---|---|
| `examples/01_python_lists_vs_numpy_arrays.py` | Main demonstration and local benchmark |
| `exercises/exercise_01.py` | List and array operations |
| `exercises/exercise_02.py` | Dtype promotion and conversion |
| `exercises/exercise_03.py` | Array properties and memory calculation |
| `exercises/exercise_04.py` | Memory requirements for common dtypes |
| `exercises/exercise_05.py` | Product revenue analytics |

## Run from the repository root

PowerShell:

```powershell
.\.venv\Scripts\python.exe .\learning\01_fundamentals\examples\01_python_lists_vs_numpy_arrays.py

.\.venv\Scripts\python.exe .\learning\01_fundamentals\exercises\exercise_01.py
.\.venv\Scripts\python.exe .\learning\01_fundamentals\exercises\exercise_02.py
.\.venv\Scripts\python.exe .\learning\01_fundamentals\exercises\exercise_03.py
.\.venv\Scripts\python.exe .\learning\01_fundamentals\exercises\exercise_04.py
.\.venv\Scripts\python.exe .\learning\01_fundamentals\exercises\exercise_05.py
```

## Validation

Run the automated smoke tests from the repository root:

```powershell
.\.venv\Scripts\python.exe -m pytest
```

Run Ruff checks:

```powershell
.\.venv\Scripts\ruff.exe check .
.\.venv\Scripts\ruff.exe format --check .
```

## Benchmark interpretation

The benchmark compares the same element-wise multiplication workload for a
Python list comprehension and a NumPy array expression. It reports the median
of repeated measurements. The output is specific to the machine, Python/NumPy
builds, workload size, and system load; it is not a universal speed guarantee.

The memory formatter uses binary units (`KiB`, `MiB`, and `GiB`) because it
divides byte counts by 1024. The recorded baseline for the learner's machine
is in [`../../docs/benchmarks/module-01-baseline.md`](../../docs/benchmarks/module-01-baseline.md).

## Key takeaways

- Python list `+` concatenates lists; NumPy array `+` performs element-wise addition.
- Python list multiplication repeats a sequence; array multiplication scales each element.
- A NumPy array normally stores elements using one dtype in a typed data buffer.
- `nbytes` reports the array element buffer, not every byte of Python/ndarray metadata.
- Vectorization removes the need to write a Python-level loop for many numerical operations.
