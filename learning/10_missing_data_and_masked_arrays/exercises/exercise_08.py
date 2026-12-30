"""Exercise 08: Integrated retail missing-data quality pipeline."""

import numpy as np


def validate_numeric_matrix(values: np.ndarray) -> np.ndarray:
    """Validate a numeric real matrix and normalize infinities to missing."""
    array = np.asarray(values)
    if array.ndim != 2 or array.size == 0:
        raise ValueError("Input must be a non-empty two-dimensional matrix.")
    if not np.issubdtype(array.dtype, np.number):
        raise TypeError("Input must contain numeric values.")
    if np.issubdtype(array.dtype, np.complexfloating):
        raise TypeError("Input must contain real values.")
    result = array.astype(np.float64, copy=True)
    result[~np.isfinite(result)] = np.nan
    return result


def impute_median(values: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Impute each observed column; leave fully missing columns unresolved."""
    result = values.copy()
    medians = np.full(result.shape[1], np.nan, dtype=np.float64)
    for column in range(result.shape[1]):
        valid = result[:, column][~np.isnan(result[:, column])]
        if valid.size:
            medians[column] = np.median(valid)
            result[np.isnan(result[:, column]), column] = medians[column]
    return result, medians


def main() -> None:
    raw_sales = np.array(
        [[15, np.nan, 9], [12, 6, np.inf], [np.nan, np.nan, np.nan], [8, 0, 7]],
        dtype=np.float64,
    )
    cleaned = validate_numeric_matrix(raw_sales)
    missing_count = np.count_nonzero(np.isnan(cleaned))
    coverage = 1 - missing_count / cleaned.size
    imputed, medians = impute_median(cleaned)

    print("EXERCISE 08: RETAIL DATA QUALITY PIPELINE")
    print("Normalized matrix:\n", cleaned)
    print("Missing observations:", missing_count)
    print("Observed coverage:", f"{coverage * 100:.1f}%")
    print("Imputation medians:", medians)
    print("Imputed matrix:\n", imputed)
    print("Unresolved observations:", np.count_nonzero(np.isnan(imputed)))
    print("Input preserved:", np.isnan(raw_sales).any() and np.isinf(raw_sales).any())
    print("Retail missing-data pipeline completed")


if __name__ == "__main__":
    main()
