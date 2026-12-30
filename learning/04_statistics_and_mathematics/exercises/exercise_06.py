"""Exercise 06: Axis and Cumulative Operations."""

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

    print("EXERCISE 06: AXIS AND CUMULATIVE OPERATIONS")
    print("-" * 55)

    print("\nProduct-wise cumulative sales:")
    print(np.cumsum(sales, axis=1))

    print("\nMonth-wise cumulative sales across products:")
    print(np.cumsum(sales, axis=0))

    monthly_totals = np.sum(sales, axis=0)
    cumulative_business_sales = np.cumsum(monthly_totals)

    print("\nMonthly business totals:", monthly_totals)
    print("Cumulative business sales:", cumulative_business_sales)

    print("\nCumulative sales for each product:")
    for product, cumulative in zip(products, np.cumsum(sales, axis=1), strict=False):
        print(f"{product}: {cumulative}")

    print("\nCumulative business sales by month:")
    for month, total in zip(months, cumulative_business_sales, strict=False):
        print(f"Up to {month}: {total}")

    print("\nShape of cumsum(axis=0):", np.cumsum(sales, axis=0).shape)
    print("Shape of cumsum(axis=1):", np.cumsum(sales, axis=1).shape)


if __name__ == "__main__":
    main()
