"""
Exercise 03: Fancy Indexing
"""

import numpy as np


def main():
    products = np.array(["Laptop", "Mouse", "Keyboard", "Webcam", "Monitor"])

    sales = np.array(
        [
            [120, 135, 128, 150, 160, 172],
            [80, 82, 90, 95, 110, 115],
            [200, 195, 210, 220, 230, 245],
            [45, 50, 48, 55, 60, 62],
            [300, 310, 305, 320, 330, 350],
        ]
    )

    print("=" * 60)
    print("EXERCISE 03: FANCY INDEXING")
    print("=" * 60)

    # Task 1: Laptop, Keyboard and Monitor
    indices = [0, 2, 4]

    selected_products = products[indices]
    selected_sales = sales[indices, :]

    print("\n1. Selected products:", selected_products)
    print("Selected sales:\n", selected_sales)

    # Task 2: January, March and June
    selected_months = sales[:, [0, 2, 5]]
    print("\n2. January, March and June:\n", selected_months)

    # Task 3: Specific row-column combinations
    selected_values = sales[[0, 2, 4], [0, 2, 5]]
    print("\n3. Specific sales values:", selected_values)

    # Task 4: Repeated index selection
    repeated_products = sales[[0, 0, 2], :]
    print("\n4. Repeated selection:\n", repeated_products)

    # Task 5: Check if fancy indexing returns a copy
    selected_copy = sales[[0, 2], :]

    print("\n5. Shares memory:", np.shares_memory(sales, selected_copy))


if __name__ == "__main__":
    main()
