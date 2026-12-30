# Module 05: Broadcasting and Vectorization

## Overview

This module explores NumPy broadcasting, vectorized computations,
universal functions, and matrix operations.

The practical scenario is retail revenue analysis. We use product sales
quantities, unit prices, discounts, and tax rates to calculate revenue.

## Learning Objectives

- Understand NumPy broadcasting rules.
- Broadcast scalars, row vectors, and column vectors.
- Perform vectorized operations without Python loops.
- Work with NumPy universal functions (ufuncs).
- Distinguish element-wise and matrix operations.
- Understand dot product and matrix multiplication.
- Normalize and standardize arrays.
- Build a retail revenue intelligence system.

## Topics

| Topic | Concepts |
|---|---|
| Broadcasting | Scalar, row, column broadcasting |
| Vectorization | Array operations without explicit loops |
| Ufuncs | add, multiply, sqrt, log1p, clip |
| Element-wise | Array arithmetic |
| Matrix Operations | dot, matmul, @ |
| Normalization | Min-max scaling |
| Standardization | Z-score |
| Integration | Retail Revenue Intelligence |

## Project Structure

```text
05_broadcasting_and_vectorization/
├── README.md
├── examples/
│   └── 01_broadcasting_and_vectorization.py
└── exercises/
    ├── exercise_01.py
    ├── exercise_02.py
    ├── exercise_03.py
    ├── exercise_04.py
    ├── exercise_05.py
    ├── exercise_06.py
    ├── exercise_07.py
    └── exercise_08.py
```

## Execution

Run from the repository root:

```powershell
.\.venv\Scripts\python.exe learning\05_broadcasting_and_vectorization\examples\01_broadcasting_and_vectorization.py
```

## Quality Checks

```powershell
.\.venv\Scripts\python.exe -m ruff format learning\05_broadcasting_and_vectorization

.\.venv\Scripts\python.exe -m ruff check learning\05_broadcasting_and_vectorization

.\.venv\Scripts\python.exe -m pytest -q
```

## Important Notes

- Broadcasting compares array dimensions from right to left.
- Two dimensions are compatible when they are equal or one of them is 1.
- `array * array` performs element-wise multiplication.
- `array @ array` performs matrix multiplication.
- `np.dot()` and `np.matmul()` have different general rules for
  higher-dimensional arrays.
- `keepdims=True` preserves dimensions for later broadcasting.
- Vectorization usually reduces Python-level loop overhead.
