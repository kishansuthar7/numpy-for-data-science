"""Exercise 01: Scalar, Row and Column Broadcasting."""

import numpy as np


def main() -> None:
    sales = np.array(
        [
            [120, 135, 150, 145, 160, 180],
            [200, 220, 210, 250, 260, 280],
            [150, 160, 170, 180, 190, 210],
            [80, 90, 85, 100, 110, 120],
        ]
    )

    products = ["Laptop", "Mouse", "Keyboard", "Monitor"]

    print("EXERCISE 01: BROADCASTING")
    print("-" * 45)

    # Scalar broadcasting.
    scalar_result = sales + 10
    print("Original shape:", sales.shape)
    print("After adding scalar 10:\n", scalar_result)

    # Column vector broadcasting.
    product_adjustments = np.array([5, 10, 15, 20]).reshape(4, 1)
    product_result = sales + product_adjustments

    print("\nProduct adjustment shape:", product_adjustments.shape)
    print("Product-adjusted sales:\n", product_result)

    # Row vector broadcasting.
    monthly_adjustments = np.array([1, 2, 3, 4, 5, 6]).reshape(1, 6)
    monthly_result = sales + monthly_adjustments

    print("\nMonthly adjustment shape:", monthly_adjustments.shape)
    print("Monthly-adjusted sales:\n", monthly_result)

    print("\nProduct-wise adjusted totals:")
    for product, total in zip(products, np.sum(product_result, axis=1), strict=True):
        print(f"{product}: {total}")


if __name__ == "__main__":
    main()
