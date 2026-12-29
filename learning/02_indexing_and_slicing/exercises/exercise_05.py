
"""
Exercise 05: np.where and Conditional Selection
"""

import numpy as np


def main():
    products = np.array([
        "Laptop", "Mouse", "Keyboard", "Webcam", "Monitor"
    ])

    june_sales = np.array([172, 115, 245, 62, 350])

    print("=" * 60)
    print("EXERCISE 05: CONDITIONAL SELECTION")
    print("=" * 60)

    # Task 1: Binary classification
    status = np.where(
        june_sales >= 200,
        "High Performer",
        "Standard"
    )

    print("\n1. Product classification:")

    for product, label in zip(products, status, strict=True):
        print(f"{product}: {label}")

    # Task 2: Three-level classification
    categories = np.select(
        [
            june_sales >= 250,
            june_sales >= 150,
        ],
        [
            "Excellent",
            "Good",
        ],
        default="Needs Improvement",
    )

    print("\n2. Three-level classification:")

    for product, category in zip(products, categories, strict=True):
        print(f"{product}: {category}")

    # Task 3: Replace low sales with zero
    adjusted_sales = np.where(
        june_sales < 100,
        0,
        june_sales
    )

    print("\n3. Adjusted sales:", adjusted_sales)

    # Task 4: Extract matching indices
    high_indices = np.where(june_sales >= 200)[0]

    print("\n4. High performer indices:", high_indices)


if __name__ == "__main__":
    main()
