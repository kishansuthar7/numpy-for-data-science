"""Exercise 01: Sum and Product."""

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

    product_totals = np.sum(sales, axis=1)
    month_totals = np.sum(sales, axis=0)

    print("EXERCISE 01: SUM AND PRODUCT")
    print("-" * 45)
    print("Total units sold:", np.sum(sales))
    print("\nProduct-wise totals:")

    for product, total in zip(products, product_totals, strict=False):
        print(f"{product}: {total}")

    print("\nMonth-wise totals:", month_totals)
    print("\nLaptop monthly sales product:", np.prod(sales[0]))
    print(
        "Difference between highest and lowest product totals:",
        np.max(product_totals) - np.min(product_totals),
    )


if __name__ == "__main__":
    main()
