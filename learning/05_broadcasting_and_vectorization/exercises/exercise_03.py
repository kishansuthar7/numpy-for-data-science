"""Exercise 03: Vectorization versus Python Loops."""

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

    loop_revenue = np.zeros(sales.shape, dtype=np.float64)

    # Traditional Python nested loops.
    for row in range(sales.shape[0]):
        for column in range(sales.shape[1]):
            loop_revenue[row, column] = sales[row, column] * unit_prices[row]

    # Vectorized NumPy operation.
    vectorized_revenue = sales * unit_prices[:, np.newaxis]

    print("EXERCISE 03: VECTORIZATION")
    print("-" * 45)

    print("Loop-based revenue:\n", loop_revenue)
    print("\nVectorized revenue:\n", vectorized_revenue)

    print(
        "\nAre both results equal?",
        np.allclose(loop_revenue, vectorized_revenue),
    )

    print("\nRevenue by product:")
    totals = np.sum(vectorized_revenue, axis=1)

    for product, total in zip(products, totals, strict=True):
        print(f"{product}: Rs. {total:,.2f}")

    print(
        "\nVectorization performs the operation on whole arrays "
        "without explicit Python-level element loops."
    )


if __name__ == "__main__":
    main()
