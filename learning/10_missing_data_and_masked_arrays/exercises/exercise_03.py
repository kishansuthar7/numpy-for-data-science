"""Exercise 03: Interpret sentinel values without destroying valid zeros."""

import numpy as np


def main() -> None:
    raw_inventory = np.array([18, -999, 0, 12, -999, 7], dtype=np.int64)
    missing_code = -999
    missing_mask = raw_inventory == missing_code
    cleaned_inventory = np.where(missing_mask, np.nan, raw_inventory).astype(np.float64)

    print("EXERCISE 03: SENTINEL VALUES")
    print("Raw inventory:", raw_inventory)
    print("Sentinel mask:", missing_mask)
    print("Cleaned inventory:", cleaned_inventory)
    print("Missing count:", np.count_nonzero(np.isnan(cleaned_inventory)))
    print("Valid zero retained:", cleaned_inventory[2] == 0)
    print("Sentinel conversion completed")


if __name__ == "__main__":
    main()
