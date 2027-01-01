# Module 10: Missing Data and Masked Arrays

## Overview

This module covers missing-value detection, NaN-aware calculations,
sentinel values, imputation, masked arrays, and missing datetime values.

The practical scenario is a retail analytics system with incomplete
product-sales observations.

## Learning Objectives

- Detect NaN, infinity, and non-finite numeric values.
- Count missing observations by row and column.
- Perform NaN-aware statistical aggregations.
- Understand why zero and missing values are different.
- Convert documented sentinel values into missing markers.
- Impute missing values using column statistics.
- Handle entirely missing columns safely.
- Work with NumPy masked arrays.
- Detect missing datetime values using NaT.
- Build a data-quality reporting pipeline.

## Topics Covered

| Topic | NumPy concepts |
|---|---|
| Detection | isnan, isfinite, count_nonzero |
| Aggregation | nansum, nanmean, nanmedian, nanstd |
| Sentinel Values | Boolean masks, where |
| Imputation | Median-based replacement |
| Masked Arrays | numpy.ma, masked_invalid, getmaskarray |
| Datetime | datetime64, NaT, isnat |
| Completeness | Axis-wise missing counts |
| Integration | Retail data-quality pipeline |

## Project Structure

    10_missing_data_and_masked_arrays/
    ├── README.md
    ├── examples/
    │   └── 01_missing_data_and_masked_arrays.py
    └── exercises/
        ├── exercise_01.py through exercise_08.py

## Execution

    .\.venv\Scripts\python.exe learning\10_missing_data_and_masked_arrays\examples\01_missing_data_and_masked_arrays.py

## Important Notes

- NaN is a floating-point missing-value marker.
- np.isnan identifies NaN; np.isfinite also excludes positive and negative infinity.
- NaN is not equal to itself, so use np.isnan rather than equality comparisons.
- A valid zero must not automatically be treated as missing.
- Positive and negative infinity are invalid observations. The integrated
  pipeline normalizes them to NaN before aggregation and median imputation.
- Raw input should be preserved separately so normalization remains auditable.
- A sentinel such as -999 is missing only when the data documentation defines it that way.
- np.nanmean and np.nanmedian ignore NaN, but all-missing slices need explicit handling.
- np.nansum returns zero for all-NaN slices by default. Check valid counts before interpreting that result.
- Median imputation is a modeling/data-cleaning choice, not recovery of the true value.
- Never invent an imputation value for an entirely missing feature.
- Masked arrays preserve the original data and maintain a separate mask.
- NaT represents a missing datetime or timedelta value. Use np.isnat to detect it.
- Keep the raw dataset unchanged so cleaning decisions remain auditable.

## Practical Project

Retail Missing-Data Quality Report:

- Detect missing sales observations.
- Measure missingness by store and product.
- Calculate valid-data statistics.
- Identify valid zero values and documented sentinel codes.
- Impute missing observations using column medians.
- Preserve columns with no valid data as unresolved.
- Use masked arrays to analyze valid observations.
- Detect missing observation dates.
- Produce a final data-quality summary.

## Quality Checks

    .\.venv\Scripts\python.exe -m ruff format learning\10_missing_data_and_masked_arrays tests\test_module_10.py
    .\.venv\Scripts\python.exe -m ruff check learning\10_missing_data_and_masked_arrays tests\test_module_10.py
    .\.venv\Scripts\python.exe -m pytest -q