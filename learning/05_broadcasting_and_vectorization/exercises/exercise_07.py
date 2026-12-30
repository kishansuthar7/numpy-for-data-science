"""Exercise 07: Normalization and Standardization."""

import numpy as np


def main() -> None:
    products = np.array(["Laptop", "Mouse", "Keyboard", "Monitor"])

    sales = np.array(
        [
            [120, 135, 150, 145, 160, 180],
            [200, 220, 210, 250, 260, 280],
            [150, 160, 170, 180, 190, 210],
            [80, 90, 85, 100, 110, 120],
        ],
        dtype=np.float64,
    )

    print("EXERCISE 07: NORMALIZATION AND STANDARDIZATION")
    print("-" * 55)

    # Min-max normalization, independently for each product.
    row_minimum = np.min(sales, axis=1, keepdims=True)
    row_maximum = np.max(sales, axis=1, keepdims=True)

    normalized = (sales - row_minimum) / (row_maximum - row_minimum)

    print("Row minimum shape:", row_minimum.shape)
    print("Row maximum shape:", row_maximum.shape)
    print("\nMin-max normalized sales:\n", normalized)

    # Z-score standardization, independently for each product.
    row_mean = np.mean(sales, axis=1, keepdims=True)
    row_std = np.std(sales, axis=1, keepdims=True)

    standardized = (sales - row_mean) / row_std

    print("\nRow mean shape:", row_mean.shape)
    print("Row standard deviation shape:", row_std.shape)
    print("\nStandardized sales:\n", standardized)

    print("\nProduct-wise normalized ranges:")
    for product, minimum, maximum in zip(
        products,
        np.min(normalized, axis=1),
        np.max(normalized, axis=1),
        strict=True,
    ):
        print(f"{product}: {minimum:.2f} to {maximum:.2f}")

    print(
        "\nNormalization rescales values. Standardization "
        "centers values around zero with unit standard deviation."
    )


if __name__ == "__main__":
    main()
