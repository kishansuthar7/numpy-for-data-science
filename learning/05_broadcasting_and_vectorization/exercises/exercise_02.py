"""Exercise 02: Broadcasting for Revenue Calculation."""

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

    unit_prices = np.array([65000, 800, 2500, 12000])

    print("EXERCISE 02: REVENUE BROADCASTING")
    print("-" * 45)

    price_column = unit_prices[:, np.newaxis]
    revenue = sales * price_column

    print("Sales shape:", sales.shape)
    print("Unit price shape:", unit_prices.shape)
    print("Broadcast price shape:", price_column.shape)
    print("Revenue matrix shape:", revenue.shape)

    print("\nRevenue matrix:\n", revenue)

    product_revenue = np.sum(revenue, axis=1)
    monthly_revenue = np.sum(revenue, axis=0)

    print("\nProduct-wise revenue:")
    for product, amount in zip(products, product_revenue, strict=True):
        print(f"{product}: Rs. {amount:,.2f}")

    print("\nMonth-wise revenue:", monthly_revenue)
    print("Total revenue: Rs.", f"{np.sum(revenue):,.2f}")


if __name__ == "__main__":
    main()
