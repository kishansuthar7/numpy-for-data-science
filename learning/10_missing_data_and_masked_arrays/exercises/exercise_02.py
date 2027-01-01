"""Exercise 02: NaN-aware aggregation and all-missing slices."""

import numpy as np


def safe_nanmean(values: np.ndarray, axis: int) -> np.ndarray:
    """Return means while leaving all-missing slices as NaN."""
    array = np.asarray(values, dtype=np.float64)
    array = np.where(np.isfinite(array), array, np.nan)
    counts = np.sum(~np.isnan(array), axis=axis)
    totals = np.nansum(array, axis=axis)
    return np.divide(
        totals,
        counts,
        out=np.full(np.shape(totals), np.nan, dtype=np.float64),
        where=counts > 0,
    )


def main() -> None:
    sales = np.array(
        [[10, np.nan, 30], [20, 40, np.nan], [np.nan, np.nan, np.nan]],
        dtype=np.float64,
    )
    sales = np.where(np.isfinite(sales), sales, np.nan)

    print("EXERCISE 02: NAN-AWARE AGGREGATION")
    print("Sales matrix:\n", sales)
    print("NaN sum:", np.nansum(sales, axis=0))
    print("NaN mean by product:", safe_nanmean(sales, axis=0))
    print("NaN mean by store:", safe_nanmean(sales, axis=1))
    print("NaN median:", np.nanmedian(sales[:2], axis=0))
    print("NaN-aware aggregation completed")


if __name__ == "__main__":
    main()
