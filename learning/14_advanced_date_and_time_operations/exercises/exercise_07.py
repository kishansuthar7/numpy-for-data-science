"""Exercise 07: Aggregate transactions by month using datetime64[M]."""

import numpy as np


def main() -> None:
    dates = np.array(
        ["2026-11-28", "2026-12-01", "2026-12-05", "2026-12-19", "2027-01-03"],
        dtype="datetime64[D]",
    )
    revenue = np.array([12000.0, 18000.0, 7500.0, 22000.0, 15000.0])
    months, inverse = np.unique(dates.astype("datetime64[M]"), return_inverse=True)
    totals = np.bincount(inverse, weights=revenue)
    counts = np.bincount(inverse)

    print("EXERCISE 07: MONTHLY AGGREGATION")
    print("Months:", months)
    print("Monthly revenue:", totals)
    print("Transaction counts:", counts)
    print("Monthly averages:", totals / counts)
    print("Monthly aggregation completed")


if __name__ == "__main__":
    main()
