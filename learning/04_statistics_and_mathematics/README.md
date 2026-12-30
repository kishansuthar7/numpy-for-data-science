
# Module 04: Statistics and Mathematics

## Overview

This module covers statistical analysis and mathematical operations
using NumPy arrays.

The practical scenario is retail sales analysis, where product-wise
and month-wise sales data are analyzed to generate business insights.

## Learning Objectives

- Perform aggregation using sum and product.
- Calculate mean, median and weighted average.
- Identify minimum and maximum values and their indexes.
- Understand variance and standard deviation.
- Calculate percentiles and quantiles.
- Understand axis-based operations.
- Perform cumulative calculations.
- Analyze correlation and covariance.
- Build a statistical analysis project.

## Topics Covered

| Topic | Concepts |
|---|---|
| Aggregation | sum, prod |
| Central Tendency | mean, median, average |
| Extrema | min, max, argmin, argmax |
| Dispersion | var, std |
| Distribution | percentile, quantile |
| Axis Operations | axis=0, axis=1 |
| Cumulative Operations | cumsum, cumprod |
| Relationships | corrcoef, cov |

## Project Structure

```text
04_statistics_and_mathematics/
├── README.md
├── examples/
│   └── 01_statistical_analysis.py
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
.\.venv\Scripts\python.exe learning\04_statistics_and_mathematics\examples\01_statistical_analysis.py
```

## Key Notes

- `axis=0` aggregates down rows, producing column-wise results.
- `axis=1` aggregates across columns, producing row-wise results.
- `argmax()` and `argmin()` return indexes.
- `std()` and `var()` use population calculations by default (`ddof=0`).
- `corrcoef()` and `cov()` treat each row as a variable by default.
- Correlation does not establish causation.

## Practical Project

Retail Statistical Intelligence System

Analyze retail sales data to identify:
- Total sales performance.
- Best and worst products.
- Monthly performance.
- Sales variability.
- Distribution of sales.
- Relationships between product sales.

## Quality Checks

```powershell
.\.venv\Scripts\python.exe -m ruff format learning\04_statistics_and_mathematics
.\.venv\Scripts\python.exe -m ruff check learning\04_statistics_and_mathematics
.\.venv\Scripts\python.exe -m pytest -q
```
