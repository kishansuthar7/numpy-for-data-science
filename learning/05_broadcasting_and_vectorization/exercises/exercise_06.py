"""Exercise 06: Broadcasting Shape Compatibility."""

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

    print("EXERCISE 06: BROADCASTING SHAPES")
    print("-" * 45)

    print("Sales shape:", sales.shape)

    # A one-dimensional vector with six values broadcasts across rows.
    monthly_targets = np.array([130, 145, 155, 165, 175, 190])
    monthly_difference = sales - monthly_targets

    print("\nMonthly targets shape:", monthly_targets.shape)
    print("Sales minus monthly targets:\n", monthly_difference)

    # A column vector with four values broadcasts down columns.
    product_targets = np.array([150, 230, 180, 100]).reshape(4, 1)
    product_difference = sales - product_targets

    print("\nProduct targets shape:", product_targets.shape)
    print("Sales minus product targets:\n", product_difference)

    # Demonstrate an incompatible shape.
    incompatible_values = np.array([1, 2, 3, 4, 5])

    print("\nAttempting incompatible broadcasting:")

    try:
        result = sales + incompatible_values
        print(result)
    except ValueError as error:
        print("Expected error:", error)

    print("\nBroadcasting rule:")
    print("Dimensions must match, or at least one dimension must be 1.")


if __name__ == "__main__":
    main()
