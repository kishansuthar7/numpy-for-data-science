"""Exercise 02: Generate date ranges and extract calendar buckets."""

import numpy as np


def main() -> None:
    dates = np.arange(np.datetime64("2026-12-01"), np.datetime64("2026-12-08"))
    month_buckets = dates.astype("datetime64[M]")
    unique_months, counts = np.unique(month_buckets, return_counts=True)

    print("EXERCISE 02: DATE RANGES")
    print("Date range:", dates)
    print("Month buckets:", month_buckets)
    print("Unique months:", unique_months)
    print("Days per month in range:", counts)
    print("Date-range generation completed")


if __name__ == "__main__":
    main()
