"""
Exercise 01: Basic Indexing and Slicing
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
    print("EXERCISE 01: BASIC INDEXING AND SLICING")
    print("=" * 60)

    # Task 1: Laptop ki all monthly sales
    laptop_sales = sales[0, :]
    print("\n1. Laptop monthly sales:", laptop_sales)

    # Task 2: Monitor ki last 3 months sales
    monitor_last_three = sales[4, -3:]
    print("\n2. Monitor last 3 months:", monitor_last_three)

    # Task 3: Mouse and Webcam, February to May
    selected_sales = sales[[1, 3], 1:5]
    print("\n3. Mouse and Webcam (Feb-May):\n", selected_sales)

    # Task 4: Keyboard ki March sales
    keyboard_march = sales[2, 2]
    print("\n4. Keyboard March sales:", keyboard_march)

    # Task 5: First and last product
    selected_products = sales[[0, -1], :]
    print("\n5. First and last product:\n", selected_products)


if __name__ == "__main__":
    main()
