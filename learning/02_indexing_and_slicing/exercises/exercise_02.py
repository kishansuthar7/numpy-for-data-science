"""
Exercise 02: Advanced Slicing and Step
"""

import numpy as np


def main():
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
    print("EXERCISE 02: ADVANCED SLICING")
    print("=" * 60)

    # Task 1: Alternate months starting January
    alternate_months = sales[:, ::2]
    print("\n1. Alternate months:\n", alternate_months)

    # Task 2: Last 3 products
    last_three_products = sales[-3:, :]
    print("\n2. Last 3 products:\n", last_three_products)

    # Task 3: Every second product
    every_second_product = sales[::2, :]
    print("\n3. Every second product:\n", every_second_product)

    # Task 4: Reverse columns
    reverse_months = sales[:, ::-1]
    print("\n4. Reversed months:\n", reverse_months)

    # Task 5: Reverse rows
    reverse_products = sales[::-1, :]
    print("\n5. Reversed products:\n", reverse_products)

    # Task 6: Last 4 columns, every second column
    selected_period = sales[:, -4::2]
    print("\n6. Selected period:\n", selected_period)


if __name__ == "__main__":
    main()
