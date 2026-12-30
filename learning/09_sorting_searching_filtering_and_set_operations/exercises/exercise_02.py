"""Exercise 02: Boolean masks, np.where, and np.nonzero."""

import numpy as np


def main() -> None:
    transaction_ids = np.array([201, 202, 203, 204, 205, 206, 207])
    revenue = np.array([1200, 8500, 3200, 15000, 600, 22000, 4100])

    high_value_mask = revenue >= 5000
    medium_value_mask = (revenue >= 2000) & (revenue < 10000)

    print("EXERCISE 02: BOOLEAN FILTERING")
    print("High-value mask:", high_value_mask)
    print("High-value transaction IDs:", transaction_ids[high_value_mask])
    print("Medium-value revenues:", revenue[medium_value_mask])
    print("Transaction labels:", np.where(revenue >= 5000, "REVIEW", "NORMAL"))
    print("Positions at or above 5000:", np.nonzero(revenue >= 5000)[0])
    print("Filtering exercise completed")


if __name__ == "__main__":
    main()
