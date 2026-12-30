"""Exercise 04: Variance and Standard Deviation."""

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

    product_variances = np.var(sales, axis=1)
    product_stds = np.std(sales, axis=1)

    print("EXERCISE 04: DISPERSION")
    print("-" * 45)
    print("Overall variance:", np.var(sales))
    print("Overall standard deviation:", np.std(sales))

    print("\nProduct-wise statistics:")
    for product, variance, std in zip(
        products, product_variances, product_stds, strict=False
    ):
        print(f"{product}: Variance={variance:.2f}, Std={std:.2f}")

    highest_variation_index = np.argmax(product_stds)
    lowest_variation_index = np.argmin(product_stds)

    print(
        "\nHighest sales variation:",
        products[highest_variation_index],
    )
    print(
        "Lowest sales variation:",
        products[lowest_variation_index],
    )

    print(
        "\nInterpretation: A higher standard deviation means sales "
        "values are more spread out around their average."
    )


if __name__ == "__main__":
    main()
