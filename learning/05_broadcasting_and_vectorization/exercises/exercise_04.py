"""Exercise 04: NumPy Universal Functions."""

import numpy as np


def main() -> None:
    sales = np.array(
        [
            [120, 135, 150, 145, 160, 180],
            [200, 220, 210, 250, 260, 280],
            [150, 160, 170, 180, 190, 210],
            [80, 90, 85, 100, 110, 120],
        ],
        dtype=np.float64,
    )

    print("EXERCISE 04: UNIVERSAL FUNCTIONS")
    print("-" * 45)

    print("\nOriginal sales:\n", sales)

    print("\nnp.add(sales, 10):\n", np.add(sales, 10))
    print("\nnp.multiply(sales, 2):\n", np.multiply(sales, 2))
    print("\nnp.sqrt(sales):\n", np.sqrt(sales))
    print("\nnp.log1p(sales):\n", np.log1p(sales))
    print("\nnp.maximum(sales, 100):\n", np.maximum(sales, 100))
    print("\nnp.clip(sales, 100, 250):\n", np.clip(sales, 100, 250))
    print("\nnp.round(sales / 3, 2):\n", np.round(sales / 3, 2))

    print("\nUfuncs apply optimized element-wise functions to NumPy arrays.")


if __name__ == "__main__":
    main()
