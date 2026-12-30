"""Exercise 08: Retail Statistical Intelligence System."""

import numpy as np


def calculate_basic_statistics(sales: np.ndarray) -> dict:
    """Calculate basic sales statistics."""
    return {
        "total": np.sum(sales),
        "mean": np.mean(sales),
        "median": np.median(sales),
        "minimum": np.min(sales),
        "maximum": np.max(sales),
        "variance": np.var(sales),
        "standard_deviation": np.std(sales),
    }


def analyze_products(
    products: np.ndarray,
    sales: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """Calculate product-wise sales totals and averages."""
    totals = np.sum(sales, axis=1)
    averages = np.mean(sales, axis=1)

    print("\nPRODUCT PERFORMANCE")
    for product, total, average in zip(products, totals, averages, strict=False):
        print(f"{product}: Total={total}, Average={average:.2f}")

    return totals, averages


def analyze_months(
    months: np.ndarray,
    sales: np.ndarray,
) -> np.ndarray:
    """Calculate monthly sales totals."""
    monthly_totals = np.sum(sales, axis=0)

    print("\nMONTHLY PERFORMANCE")
    for month, total in zip(months, monthly_totals, strict=False):
        print(f"{month}: {total} units")

    return monthly_totals


def analyze_distribution(sales: np.ndarray) -> None:
    """Analyze percentiles and interquartile range."""
    q1, median, q3 = np.percentile(sales, [25, 50, 75])
    iqr = q3 - q1

    print("\nSALES DISTRIBUTION")
    print(f"Q1: {q1:.2f}")
    print(f"Median: {median:.2f}")
    print(f"Q3: {q3:.2f}")
    print(f"IQR: {iqr:.2f}")


def analyze_relationships(products: np.ndarray, sales: np.ndarray) -> None:
    """Calculate correlation and covariance between products."""
    correlation = np.corrcoef(sales)
    covariance = np.cov(sales)

    print("\nCORRELATION MATRIX")
    print(np.round(correlation, 3))

    print("\nCOVARIANCE MATRIX")
    print(np.round(covariance, 2))

    print(f"\n{products[0]} vs {products[1]} correlation: {correlation[0, 1]:.3f}")


def generate_insights(
    products: np.ndarray,
    months: np.ndarray,
    product_totals: np.ndarray,
    monthly_totals: np.ndarray,
) -> None:
    """Generate useful business insights."""
    best_product_index = np.argmax(product_totals)
    worst_product_index = np.argmin(product_totals)

    best_month_index = np.argmax(monthly_totals)
    worst_month_index = np.argmin(monthly_totals)

    print("\nBUSINESS INSIGHTS")
    print(
        f"Best product: {products[best_product_index]} "
        f"({product_totals[best_product_index]} units)"
    )
    print(
        f"Lowest-performing product: {products[worst_product_index]} "
        f"({product_totals[worst_product_index]} units)"
    )
    print(
        f"Best month: {months[best_month_index]} "
        f"({monthly_totals[best_month_index]} units)"
    )
    print(
        f"Lowest-performing month: {months[worst_month_index]} "
        f"({monthly_totals[worst_month_index]} units)"
    )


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

    print("=" * 60)
    print("         RETAIL STATISTICAL INTELLIGENCE SYSTEM")
    print("=" * 60)

    print("\nSALES DATA")
    print(sales)

    statistics = calculate_basic_statistics(sales)

    print("\nOVERALL STATISTICS")
    for metric, value in statistics.items():
        print(f"{metric.replace('_', ' ').title()}: {value:.2f}")

    product_totals, _ = analyze_products(products, sales)
    monthly_totals = analyze_months(months, sales)

    print("\nCUMULATIVE MONTHLY BUSINESS SALES")
    print(np.cumsum(monthly_totals))

    analyze_distribution(sales)
    analyze_relationships(products, sales)

    generate_insights(
        products,
        months,
        product_totals,
        monthly_totals,
    )

    print("\n" + "=" * 60)
    print("STATISTICAL ANALYSIS COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()
