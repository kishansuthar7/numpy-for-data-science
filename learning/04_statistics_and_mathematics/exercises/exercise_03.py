"""Exercise 03: Minimum, Maximum and Indexes."""

import numpy as np


def main() -> None:
    products = np.array(["Laptop", "Mouse", "Keyboard", "Monitor"])
    months = np.array(["Jan", "Feb", "Mar", "Apr", "May", "Jun"])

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

    print("EXERCISE 03: MINIMUM, MAXIMUM AND INDEXES")
    print("-" * 50)

    print("Minimum individual sales:", np.min(sales))
    print("Maximum individual sales:", np.max(sales))

    best_product_index = np.argmax(product_totals)
    worst_product_index = np.argmin(product_totals)

    print(
        f"\nBest-selling product: {products[best_product_index]} "
        f"({product_totals[best_product_index]} units)"
    )

    print(
        f"Lowest-selling product: {products[worst_product_index]} "
        f"({product_totals[worst_product_index]} units)"
    )

    best_month_index = np.argmax(month_totals)
    worst_month_index = np.argmin(month_totals)

    print(
        f"\nBest month: {months[best_month_index]} "
        f"({month_totals[best_month_index]} units)"
    )

    print(
        f"Worst month: {months[worst_month_index]} "
        f"({month_totals[worst_month_index]} units)"
    )

    print("\nMaximum sales month for each product:")

    best_month_indices = np.argmax(sales, axis=1)

    for product, row, index in zip(products, sales, best_month_indices, strict=True):
        print(f"{product}: {months[index]} ({row[index]} units)")


if __name__ == "__main__":
    main()
