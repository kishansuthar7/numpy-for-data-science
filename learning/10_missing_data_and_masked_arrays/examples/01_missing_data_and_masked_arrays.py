"""Module 10: Missing Data and Masked Arrays.

Scenario:
A retail analytics pipeline receives incomplete product-sales observations.
Rows are stores, columns are products, and a value is units sold.
A zero means a measured zero sale; NaN means the observation is missing.
"""

from __future__ import annotations

import numpy as np


def safe_nanmean(values: np.ndarray, axis: int) -> np.ndarray:
    """Calculate a NaN-aware mean without warnings for all-missing slices."""
    array = np.asarray(values, dtype=np.float64)
    array = np.where(np.isfinite(array), array, np.nan)
    valid_counts = np.sum(~np.isnan(array), axis=axis)
    totals = np.nansum(array, axis=axis)
    return np.divide(
        totals,
        valid_counts,
        out=np.full(np.shape(totals), np.nan, dtype=np.float64),
        where=valid_counts > 0,
    )


def median_impute_by_column(
    values: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """Fill missing cells with each column's median; preserve all-NaN columns."""
    array = np.asarray(values, dtype=np.float64).copy()
    if array.ndim != 2:
        raise ValueError("values must be a two-dimensional matrix")
    array[~np.isfinite(array)] = np.nan

    medians = np.full(array.shape[1], np.nan, dtype=np.float64)
    for column in range(array.shape[1]):
        column_values = array[:, column]
        valid_values = column_values[~np.isnan(column_values)]
        if valid_values.size:
            medians[column] = np.median(valid_values)
            missing_rows = np.isnan(column_values)
            array[missing_rows, column] = medians[column]
    return array, medians


def main() -> None:
    stores = np.array(["Jaipur", "Delhi", "Mumbai", "Bengaluru"])
    products = np.array(["Laptop", "Mouse", "Keyboard", "Monitor", "Camera"])
    raw_sales = np.array(
        [
            [12, np.nan, 8, 5, np.nan],
            [9, 14, np.nan, 7, np.nan],
            [np.nan, np.nan, np.nan, np.nan, np.nan],
            [5, 0, 6, 4, np.nan],
        ],
        dtype=np.float64,
    )

    original_nan_mask = np.isnan(raw_sales)
    infinite_mask = np.isinf(raw_sales)
    non_finite_mask = ~np.isfinite(raw_sales)
    sales = np.where(np.isfinite(raw_sales), raw_sales, np.nan)

    print("=" * 66)
    print("          RETAIL MISSING-DATA QUALITY REPORT")
    print("=" * 66)
    print("Rows = stores | Columns = products | Values = units sold")
    print("Products:", products)
    print("Stores:", stores)
    print("Raw sales matrix:\n", sales)

    print("\n1. DETECTING MISSING AND NON-FINITE VALUES")
    missing_mask = np.isnan(sales)
    print("Missing mask after normalization:\n", missing_mask)
    print("Original NaN cells:", np.count_nonzero(original_nan_mask))
    print("Infinite cells normalized to NaN:", np.count_nonzero(infinite_mask))
    print("Missing cells:", np.count_nonzero(missing_mask))
    print("Missing by store:", np.sum(missing_mask, axis=1))
    print("Missing by product:", np.sum(missing_mask, axis=0))
    print("Non-finite cells in original input:", np.count_nonzero(non_finite_mask))
    print("Missing percentage:", f"{missing_mask.mean() * 100:.1f}%")

    print("\n2. NAN-AWARE AGGREGATIONS")
    product_means = safe_nanmean(sales, axis=0)
    store_means = safe_nanmean(sales, axis=1)
    store_counts = np.sum(np.isfinite(sales), axis=1)
    store_totals = np.nansum(sales, axis=1)
    store_totals = np.where(store_counts > 0, store_totals, np.nan)
    print("Mean units by product:", product_means)
    print("Mean units by store:", store_means)
    print("Total observed units by store:", store_totals)
    print("Valid observations by store:", store_counts)

    print("\n3. ZERO, NAN, INFINITY, AND SENTINEL VALUES")
    stock = np.array([25, -999, 0, 18, -999], dtype=np.float64)
    sentinel_mask = stock == -999
    cleaned_stock = np.where(sentinel_mask, np.nan, stock)
    print("Raw stock:", stock)
    print("Sentinel mask:", sentinel_mask)
    print("After replacing documented -999 sentinel:", cleaned_stock)
    print("Zero is preserved as a valid measurement:", cleaned_stock[2] == 0)
    print("NaN detected:", np.isnan(cleaned_stock))
    print("Finite values:", np.isfinite(cleaned_stock))

    print("\n4. MEDIAN IMPUTATION BY PRODUCT")
    imputed_sales, product_medians = median_impute_by_column(sales)
    unresolved_columns = np.isnan(product_medians)
    print("Product medians:", product_medians)
    print("Imputed sales matrix:\n", imputed_sales)
    print("Products with no observations:", products[unresolved_columns])
    print("Remaining missing cells:", np.count_nonzero(np.isnan(imputed_sales)))

    print("\n5. MASKED ARRAYS")
    masked_sales = np.ma.masked_invalid(sales)
    masked_product_means = np.ma.mean(masked_sales, axis=0)
    print("Masked sales:\n", masked_sales)
    print("Mask:\n", np.ma.getmaskarray(masked_sales))
    print("Masked mean by product:", masked_product_means)
    print("Filled masked mean:", masked_product_means.filled(np.nan))
    print("Underlying raw sales remain unchanged:\n", raw_sales)

    print("\n6. MISSING DATETIME VALUES")
    observation_dates = np.array(
        ["2026-12-01", "2026-12-02", "NaT", "2026-12-04"],
        dtype="datetime64[D]",
    )
    date_missing = np.isnat(observation_dates)
    print("Observation dates:", observation_dates)
    print("Missing-date mask:", date_missing)
    print("Valid observation dates:", observation_dates[~date_missing])

    print("\n7. ROW-LEVEL DATA QUALITY")
    missing_per_store = np.sum(~np.isfinite(sales), axis=1)
    complete_store_mask = missing_per_store == 0
    acceptable_store_mask = missing_per_store <= 2
    print("Missing values per store:", missing_per_store)
    print("Complete stores:", stores[complete_store_mask])
    print("Stores with at most two missing products:", stores[acceptable_store_mask])

    print("\n8. FINAL QUALITY SUMMARY")
    observed_cells = np.count_nonzero(np.isfinite(sales))
    print("Total cells:", sales.size)
    print("Observed cells:", observed_cells)
    print("Missing cells:", np.count_nonzero(missing_mask))
    print("Observed-data coverage:", f"{observed_cells / sales.size * 100:.1f}%")
    print("Original data shape preserved:", imputed_sales.shape == sales.shape)
    print("Raw input still contains original NaN markers:", np.isnan(raw_sales).any())
    print("Raw input still contains original infinities:", np.isinf(raw_sales).any())

    print("\n" + "=" * 66)
    print("MISSING-DATA ANALYSIS COMPLETED")
    print("=" * 66)


if __name__ == "__main__":
    main()
