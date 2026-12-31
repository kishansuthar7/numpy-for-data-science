"""Exercise 02: Repeated-index aggregation."""

import numpy as np


def main():
    category_ids = np.array([0, 1, 0, 2, 1, 0])
    sales = np.array([100, 200, 50, 300, 75, 25])

    totals = np.zeros(3, dtype=np.int64)

    np.add.at(totals, category_ids, sales)

    print("Category IDs:", category_ids)
    print("Transactions:", sales)
    print("Category totals:", totals)


if __name__ == "__main__":
    main()
