"""
Exercise 07: Combined Data Selection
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
    print("EXERCISE 07: COMBINED DATA SELECTION")
    print("=" * 60)

    # Task 1: January and June columns
    first_last_month = sales[:, [0, 5]]

    print("\n1. January and June sales:\n", first_last_month)

    # Task 2: Products with June sales > 150
    june_sales = sales[:, 5]

    mask = june_sales > 150

    print("\n2. Products above 150 in June:", products[mask])

    # Task 3: Selected products and selected months
    selected = sales[[0, 2, 4], :][:, [0, 2, 5]]

    print("\n3. Selected product-month matrix:\n", selected)

    # Task 4: Products where every month has sales > 100
    all_months_mask = np.all(sales > 100, axis=1)

    print("\n4. Consistently high performers:")
    print(products[all_months_mask])

    # Task 5: Replace all sales below 100 with zero
    cleaned_sales = np.where(sales < 100, 0, sales)

    print("\n5. Filtered sales matrix:\n", cleaned_sales)

    # Task 6: Find maximum June sales and product
    best_index = np.argmax(june_sales)

    print("\n6. Best June product:", products[best_index])
    print("Sales:", june_sales[best_index])


if __name__ == "__main__":
    main()
