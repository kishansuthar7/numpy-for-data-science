
"""
Exercise 06: Views vs Copies
"""

import numpy as np


def main():
    sales = np.array([
        [120, 135, 128, 150],
        [80, 82, 90, 95],
        [200, 195, 210, 220],
        [45, 50, 48, 55],
    ])

    print("=" * 60)
    print("EXERCISE 06: VIEWS VS COPIES")
    print("=" * 60)

    # Task 1: Create a view
    sales_view = sales[0:2, 0:2]

    print("\n1. Original:\n", sales)
    print("View:\n", sales_view)

    print("Shares memory:", np.shares_memory(sales, sales_view))

    # Task 2: Modify view
    sales_view[0, 0] = 999

    print("\n2. Original after modifying view:\n", sales)

    # Restore original
    sales[0, 0] = 120

    # Task 3: Create independent copy
    sales_copy = sales[0:2, 0:2].copy()

    sales_copy[0, 0] = 777

    print("\n3. Original after modifying copy:\n", sales)
    print("Modified copy:\n", sales_copy)

    # Task 4: Verify independent memory
    print(
        "\n4. Copy shares memory:",
        np.shares_memory(sales, sales_copy)
    )

    # Task 5: Advanced indexing creates a copy
    fancy_copy = sales[[0, 2], :]

    print(
        "\n5. Fancy indexing shares memory:",
        np.shares_memory(sales, fancy_copy)
    )


if __name__ == "__main__":
    main()
