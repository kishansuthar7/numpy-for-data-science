"""Exercise 08: Retail Revenue Intelligence System."""

import numpy as np


def calculate_revenue(
    sales: np.ndarray,
    unit_prices: np.ndarray,
    discount_rates: np.ndarray,
    tax_rate: float,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Calculate gross, discounted, and final revenue."""
    price_column = unit_prices[:, np.newaxis]
    discount_column = discount_rates[:, np.newaxis]

    gross_revenue = sales * price_column
    discount_amount = gross_revenue * discount_column
    discounted_revenue = gross_revenue - discount_amount

    tax_amount = discounted_revenue * tax_rate
    final_revenue = discounted_revenue + tax_amount

    return gross_revenue, discounted_revenue, final_revenue


def generate_report(
    products: np.ndarray,
    months: np.ndarray,
    gross_revenue: np.ndarray,
    discounted_revenue: np.ndarray,
    final_revenue: np.ndarray,
) -> None:
    """Print product-wise and month-wise revenue insights."""
    product_revenue = np.sum(final_revenue, axis=1)
    monthly_revenue = np.sum(final_revenue, axis=0)

    best_product_index = np.argmax(product_revenue)
    best_month_index = np.argmax(monthly_revenue)

    print("\nREVENUE REPORT")

    for product, amount in zip(products, product_revenue, strict=True):
        print(f"{product}: Rs. {amount:,.2f}")

    print("\nMONTHLY REVENUE")

    for month, amount in zip(months, monthly_revenue, strict=True):
        print(f"{month}: Rs. {amount:,.2f}")

    print("\nBUSINESS INSIGHTS")
    print(
        f"Best product: {products[best_product_index]} "
        f"(Rs. {product_revenue[best_product_index]:,.2f})"
    )
    print(
        f"Best month: {months[best_month_index]} "
        f"(Rs. {monthly_revenue[best_month_index]:,.2f})"
    )
    print(f"Gross revenue: Rs. {np.sum(gross_revenue):,.2f}")
    print(f"Revenue after discounts: Rs. {np.sum(discounted_revenue):,.2f}")
    print(f"Final revenue including tax: Rs. {np.sum(final_revenue):,.2f}")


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
    tax_rate = 0.18

    print("=" * 60)
    print("          RETAIL REVENUE INTELLIGENCE SYSTEM")
    print("=" * 60)

    print("\nSALES QUANTITIES")
    print(sales)

    print("\nUNIT PRICES:", unit_prices)
    print("DISCOUNT RATES:", discount_rates)
    print(f"TAX RATE: {tax_rate:.0%}")

    gross, discounted, final = calculate_revenue(
        sales,
        unit_prices,
        discount_rates,
        tax_rate,
    )

    print("\nGROSS REVENUE MATRIX")
    print(gross)

    print("\nDISCOUNTED REVENUE MATRIX")
    print(discounted)

    print("\nFINAL REVENUE MATRIX")
    print(final)

    generate_report(products, months, gross, discounted, final)

    print("\n" + "=" * 60)
    print("PROJECT COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()
