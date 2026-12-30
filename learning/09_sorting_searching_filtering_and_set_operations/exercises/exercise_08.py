"""Exercise 08: NumPy set operations for product catalog comparison."""

import numpy as np


def main() -> None:
    store_a = np.array(["LAP", "MOU", "KEY", "MON", "TAB", "MOU"])
    store_b = np.array(["LAP", "MON", "CAM", "HEAD", "CAM"])
    all_codes = np.array(["LAP", "MOU", "KEY", "MON", "TAB", "CAM", "HEAD"])

    common = np.intersect1d(store_a, store_b)
    combined = np.union1d(store_a, store_b)
    only_a = np.setdiff1d(store_a, store_b)
    only_b = np.setdiff1d(store_b, store_a)
    symmetric_difference = np.setxor1d(store_a, store_b)
    stocked_by_a = np.isin(all_codes, store_a)

    print("EXERCISE 08: SET OPERATIONS")
    print("Common catalog:", common)
    print("Combined unique catalog:", combined)
    print("Only in store A:", only_a)
    print("Only in store B:", only_b)
    print("Symmetric difference:", symmetric_difference)
    print("All-code membership in store A:", stocked_by_a)
    print("Set operations completed")


if __name__ == "__main__":
    main()
