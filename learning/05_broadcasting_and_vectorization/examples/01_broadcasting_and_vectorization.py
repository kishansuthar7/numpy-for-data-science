"""Module 05: Broadcasting and Vectorization.

Scenario:
Calculate retail revenue using sales quantities, prices, discounts,
and NumPy vectorized operations.
"""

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
        ],
        dtype=np.float64,
    )

    unit_prices = np.array([65000, 800, 2500, 12000], dtype=np.float64)
    discount_rates = np.array([0.10, 0.05, 0.08, 0.12])
    monthly_weights = np.array([0.05, 0.10, 0.15, 0.20, 0.20, 0.30])

    print("=" * 65)
    print("          BROADCASTING AND VECTORIZATION")
    print("=" * 65)

    print("\n1. DATA SHAPES")
    print("Sales shape:", sales.shape)
    print("Unit prices shape:", unit_prices.shape)
    print("Products:", products)
    print("Months:", months)

    # Broadcasting with a scalar.
    print("\n2. SCALAR BROADCASTING")
    increased_sales = sales + 10
    print("Original first product sales:", sales[0])
    print("After adding 10:", increased_sales[0])

    # Broadcasting a column vector across all months.
    print("\n3. COLUMN BROADCASTING")
    product_adjustments = np.array([5, 10, 15, 20])[:, np.newaxis]
    adjusted_sales = sales + product_adjustments
    print("Adjustment shape:", product_adjustments.shape)
    print("Adjusted sales:\n", adjusted_sales)

    # Broadcasting product prices across monthly sales.
    print("\n4. REVENUE USING BROADCASTING")
    price_column = unit_prices[:, np.newaxis]
    gross_revenue = sales * price_column
    print("Price column shape:", price_column.shape)
    print("Revenue matrix shape:", gross_revenue.shape)
    print("Gross revenue:\n", gross_revenue)

    # Apply product-wise discounts.
    print("\n5. PRODUCT-WISE DISCOUNTS")
    discount_column = discount_rates[:, np.newaxis]
    discount_amount = gross_revenue * discount_column
    net_revenue = gross_revenue - discount_amount

    print("Discount rates:", discount_rates)
    print("Net revenue:\n", net_revenue)
    print("Total net revenue:", np.sum(net_revenue))

    # Universal functions.
    print("\n6. UNIVERSAL FUNCTIONS")
    print("Square root of sales:\n", np.sqrt(sales))
    print("Logarithm of sales:\n", np.log1p(sales))
    print("Sales clipped between 100 and 250:\n", np.clip(sales, 100, 250))
    print("Add 10 using np.add:\n", np.add(sales, 10))

    # Vectorized matrix multiplication.
    print("\n7. MATRIX OPERATIONS")
    weighted_sales = sales @ monthly_weights

    print("Monthly weights:", monthly_weights)
    print("Weighted sales by product:", weighted_sales)
    print("Using np.dot:", np.dot(sales, monthly_weights))
    print("Using np.matmul:", np.matmul(sales, monthly_weights))

    # Row-wise normalization using keepdims.
    print("\n8. NORMALIZATION")
    row_minimum = np.min(sales, axis=1, keepdims=True)
    row_maximum = np.max(sales, axis=1, keepdims=True)

    normalized_sales = (sales - row_minimum) / (row_maximum - row_minimum)

    print("Row minimum shape:", row_minimum.shape)
    print("Row maximum shape:", row_maximum.shape)
    print("Normalized sales:\n", normalized_sales)

    # Row-wise standardization.
    print("\n9. STANDARDIZATION")
    row_mean = np.mean(sales, axis=1, keepdims=True)
    row_std = np.std(sales, axis=1, keepdims=True)

    standardized_sales = (sales - row_mean) / row_std
    print("Standardized sales:\n", standardized_sales)

    # Business insights.
    print("\n10. BUSINESS INSIGHTS")
    product_revenue = np.sum(net_revenue, axis=1)
    monthly_revenue = np.sum(net_revenue, axis=0)

    best_product_index = np.argmax(product_revenue)
    best_month_index = np.argmax(monthly_revenue)

    print(
        f"Best product by net revenue: "
        f"{products[best_product_index]} "
        f"(Rs. {product_revenue[best_product_index]:,.2f})"
    )
    print(
        f"Best month by net revenue: "
        f"{months[best_month_index]} "
        f"(Rs. {monthly_revenue[best_month_index]:,.2f})"
    )
    print(f"Total net revenue: Rs. {np.sum(net_revenue):,.2f}")

    print("\n" + "=" * 65)
    print("ANALYSIS COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    main()
