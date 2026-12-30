"""Exercise 02: Mean, Median and Weighted Average."""

import numpy as np


def main() -> None:
    products = np.array(["Laptop", "Mouse", "Keyboard", "Monitor"])

    sales = np.array(
        [
            [120, 135, 150, 145, 160, 180],
            [200, 220, 210, 250, 260, 280],
            [150, 160, 170, 180, 190, 210],
            [80, 90, 85, 100, 110, 120],
        ]
    )

    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

    print("EXERCISE 02: CENTRAL TENDENCY")
    print("-" * 45)
    print("Overall mean:", np.mean(sales))
    print("Overall median:", np.median(sales))

    print("\nProduct-wise mean:")
    for product, average in zip(products, np.mean(sales, axis=1), strict=False):
        print(f"{product}: {average:.2f}")

    print("\nMonth-wise mean:")
    for month, average in zip(
        months,
        np.mean(
            sales,
            axis=0,
        ),
        strict=False,
    ):
        print(f"{month}: {average:.2f}")

    weights = np.array([1, 2, 3, 4, 5, 6])
    laptop_weighted_average = np.average(sales[0], weights=weights)

    print("\nLaptop normal average:", np.mean(sales[0]))
    print("Laptop weighted average:", laptop_weighted_average)

    print(
        "\nInterpretation: Weighted average gives greater importance "
        "to months with higher weights."
    )


if __name__ == "__main__":
    main()
