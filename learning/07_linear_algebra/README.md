# Module 07: Linear Algebra with NumPy

## Overview

This module covers vectors, matrices, matrix operations, linear systems,
determinants, inverses, eigenvalues, and least-squares regression.

The practical scenario is retail analytics and sales prediction.

## Learning Objectives

- Understand vectors, matrices, dimensions, and shapes.
- Perform vector and matrix arithmetic.
- Understand dot product, inner product, and matrix multiplication.
- Apply transpose operations.
- Calculate determinants and matrix rank.
- Calculate matrix inverses.
- Solve systems of linear equations.
- Calculate eigenvalues and eigenvectors.
- Use least squares for a simple regression model.

## Topics Covered

| Topic | NumPy Concepts |
|---|---|
| Vectors and Matrices | ndarray, shape |
| Vector Operations | norm, addition, subtraction |
| Matrix Arithmetic | add, subtract, multiply |
| Products | dot, inner, matmul, @ |
| Transpose | T, transpose |
| Determinants | linalg.det |
| Rank | linalg.matrix_rank |
| Inverse | linalg.inv |
| Linear Systems | linalg.solve |
| Eigenvalues | linalg.eig |
| Least Squares | linalg.lstsq |

## Project Structure

```text
07_linear_algebra/
├── README.md
├── examples/
│   └── 01_linear_algebra.py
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

From the repository root:

```powershell
.\.venv\Scripts\python.exe learning\07_linear_algebra\examples\01_linear_algebra.py
```

## Important Notes

- A vector is commonly represented as a one-dimensional array.
- A matrix is a two-dimensional array.
- Matrix multiplication requires compatible inner dimensions.
- Element-wise multiplication and matrix multiplication are different.
- A square matrix has a determinant.
- Only a square, non-singular matrix has an ordinary inverse.
- `np.linalg.solve(A, b)` solves Ax = b when the system is suitable.
- Eigenvectors are defined up to nonzero scaling.
- Least squares finds coefficients that minimize the sum of squared residuals.
- Solving a system is generally preferable to explicitly calculating an inverse.

## Practical Project

Retail Sales Prediction using Least Squares Regression.

Use advertising spend as a feature and sales as the target.
Estimate regression coefficients, generate predictions, and evaluate
the fitted model using residuals and RMSE.

## Quality Checks

```powershell
.\.venv\Scripts\python.exe -m ruff format learning\07_linear_algebra

.\.venv\Scripts\python.exe -m ruff check learning\07_linear_algebra

.\.venv\Scripts\python.exe -m pytest -q
```