"""
Module 04: NumPy Statistics and Mathematics

Scenario:
Analyze six months of retail product sales using NumPy.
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
        dtype=np.int64,
    )

    print("=" * 65)
    print("             RETAIL SALES STATISTICAL ANALYSIS")
    print("=" * 65)

    print("\n1. ORIGINAL DATA")
    print("Products:", products)
    print("Months:", months)
    print("Sales:\n", sales)

    # 2. SUM AND PRODUCT
    print("\n2. SUM AND PRODUCT")
    print("Total units sold:", np.sum(sales))
    print("Product-wise total:", np.sum(sales, axis=1))
    print("Month-wise total:", np.sum(sales, axis=0))
    print("Product of first month's sales:", np.prod(sales[:, 0]))

    # 3. MEAN, MEDIAN AND WEIGHTED AVERAGE
    print("\n3. CENTRAL TENDENCY")
    print("Overall mean:", np.mean(sales))
    print("Overall median:", np.median(sales))
    print("Product-wise mean:", np.mean(sales, axis=1))
    print("Month-wise mean:", np.mean(sales, axis=0))

    weights = np.array([0.10, 0.15, 0.20, 0.20, 0.15, 0.20])
    print("Weighted average for Laptop:", np.average(sales[0], weights=weights))

    # 4. MIN, MAX, ARGMIN AND ARGMAX
    print("\n4. MINIMUM AND MAXIMUM")
    print("Minimum sales:", np.min(sales))
    print("Maximum sales:", np.max(sales))

    product_totals = np.sum(sales, axis=1)
    best_product_index = np.argmax(product_totals)
    lowest_product_index = np.argmin(product_totals)

    print("Best-selling product:", products[best_product_index])
    print("Lowest-selling product:", products[lowest_product_index])

    month_totals = np.sum(sales, axis=0)
    print("Best month:", months[np.argmax(month_totals)])
    print("Lowest month:", months[np.argmin(month_totals)])

    # 5. VARIANCE AND STANDARD DEVIATION
    print("\n5. DISPERSION")
    print("Overall variance:", np.var(sales))
    print("Overall standard deviation:", np.std(sales))
    print("Product-wise standard deviation:", np.std(sales, axis=1))

    # 6. PERCENTILES AND QUANTILES
    print("\n6. PERCENTILES AND QUANTILES")
    print("25th percentile:", np.percentile(sales, 25))
    print("50th percentile:", np.percentile(sales, 50))
    print("75th percentile:", np.percentile(sales, 75))
    print("Quantiles:", np.quantile(sales, [0.25, 0.50, 0.75]))

    # 7. CUMULATIVE OPERATIONS
    print("\n7. CUMULATIVE OPERATIONS")
    print("Laptop cumulative sales:", np.cumsum(sales[0]))
    print("Mouse cumulative sales:", np.cumsum(sales[1]))
    print("Cumulative total across all products:", np.cumsum(np.sum(sales, axis=0)))

    # 8. CORRELATION AND COVARIANCE
    print("\n8. RELATIONSHIP BETWEEN PRODUCTS")
    correlation_matrix = np.corrcoef(sales)
    covariance_matrix = np.cov(sales)

    print("Correlation matrix:\n", correlation_matrix)
    print("Covariance matrix:\n", covariance_matrix)
    print(
        "Laptop-Mouse correlation:",
        correlation_matrix[0, 1],
    )

    # 9. BUSINESS INSIGHTS
    print("\n9. BUSINESS INSIGHTS")
    print(f"Total units sold: {np.sum(sales)}")
    print(
        f"Best-selling product: {products[best_product_index]} "
        f"({product_totals[best_product_index]} units)"
    )
    print(
        f"Best-performing month: {months[np.argmax(month_totals)]} "
        f"({np.max(month_totals)} units)"
    )

    laptop_growth = sales[0, -1] - sales[0, 0]
    print(f"Laptop sales change from Jan to Jun: {laptop_growth} units")

    print("\n" + "=" * 65)
    print("ANALYSIS COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    main()
