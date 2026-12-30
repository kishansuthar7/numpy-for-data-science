"""Exercise 07: Measure row and column completeness."""

import numpy as np


def main() -> None:
    store_names = np.array(["Jaipur", "Delhi", "Mumbai", "Bengaluru"])
    sales = np.array(
        [[10, np.nan, 5], [8, 9, 7], [np.nan, np.nan, np.nan], [4, 0, 6]],
        dtype=np.float64,
    )
    missing_mask = np.isnan(sales)
    missing_by_store = np.sum(missing_mask, axis=1)
    missing_by_product = np.sum(missing_mask, axis=0)
    complete_stores = missing_by_store == 0
    acceptable_stores = missing_by_store <= 1

    print("EXERCISE 07: COMPLETENESS REPORT")
    print("Missing count by store:", missing_by_store)
    print("Missing count by product:", missing_by_product)
    print("Complete stores:", store_names[complete_stores])
    print("Stores with at most one missing value:", store_names[acceptable_stores])
    print("Rows selected for review:\n", sales[acceptable_stores])
    print("Completeness report completed")


if __name__ == "__main__":
    main()
