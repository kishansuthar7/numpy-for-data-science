"""Exercise 04: Median imputation with all-missing-column protection."""

import numpy as np


def median_impute_columns(
    values: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """Impute NaN with column medians and preserve empty columns as NaN."""
    array = np.asarray(values, dtype=np.float64).copy()
    if array.ndim != 2:
        raise ValueError("Input must be a two-dimensional matrix.")
    array[~np.isfinite(array)] = np.nan

    medians = np.full(array.shape[1], np.nan, dtype=np.float64)
    for column in range(array.shape[1]):
        column_values = array[:, column]
        valid_values = column_values[~np.isnan(column_values)]
        if valid_values.size:
            medians[column] = np.median(valid_values)
            array[np.isnan(column_values), column] = medians[column]
    return array, medians


def main() -> None:
    measurements = np.array(
        [[10, np.nan, np.nan], [20, 4, np.nan], [np.nan, 8, np.nan]],
        dtype=np.float64,
    )
    imputed, medians = median_impute_columns(measurements)
    print("EXERCISE 04: MEDIAN IMPUTATION")
    print("Original matrix:\n", measurements)
    print("Column medians:", medians)
    print("Imputed matrix:\n", imputed)
    print("Unresolved missing cells:", np.count_nonzero(np.isnan(imputed)))
    print("Original preserved:", np.isnan(measurements).any())
    print("Median imputation completed")


if __name__ == "__main__":
    main()
