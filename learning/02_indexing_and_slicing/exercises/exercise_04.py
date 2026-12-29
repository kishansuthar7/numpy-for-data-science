"""
Exercise 04: Boolean Indexing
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
    print("EXERCISE 04: BOOLEAN INDEXING")
    print("=" * 60)

    june_sales = sales[:, 5]

    # Task 1: Products with June sales > 200
    mask = june_sales > 200

    print("\n1. Boolean mask:", mask)
    print("High performers:", products[mask])

    # Task 2: Products with June sales < 100
    low_mask = june_sales < 100

    print("\n2. Low performers:", products[low_mask])

    # Task 3: Products with June sales between 100 and 250
    middle_mask = (june_sales >= 100) & (june_sales <= 250)

    print("\n3. Middle performers:", products[middle_mask])

    # Task 4: Products that sold more than 100 units in every month
    all_months_mask = np.all(sales > 100, axis=1)

    print("\n4. More than 100 every month:", products[all_months_mask])

    # Task 5: Products that sold more than 200 units in at least one month
    any_month_mask = np.any(sales > 200, axis=1)

    print("\n5. More than 200 in any month:", products[any_month_mask])


if __name__ == "__main__":
    main()
