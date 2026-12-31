"""Exercise 08: Retail sales intelligence mini-project."""

import numpy as np


def main():
    # Each row represents a day.
    # Each column represents a product.
    daily_units = np.array(
        [
            [12, 8, 15, 5],
            [14, 7, 12, 6],
            [16, 9, 18, 7],
            [13, 11, 16, 8],
            [18, 10, 20, 9],
            [17, 12, 19, 10],
            [20, 13, 22, 11],
        ]
    )

    prices = np.array([100.0, 150.0, 80.0, 200.0])

    # Total units sold for each product.
    product_totals = daily_units.sum(axis=0)

    # Revenue for each day.
    daily_revenue = np.einsum(
        "dp,p->d",
        daily_units,
        prices,
    )

    # Three-day rolling average for every product.
    windows = np.lib.stride_tricks.sliding_window_view(
        daily_units,
        window_shape=3,
        axis=0,
    )

    rolling_means = windows.mean(axis=-1)

    # Identify the two highest-selling products.
    top_indices = np.argsort(product_totals)[-2:][::-1]

    print("Units sold per product:", product_totals)
    print("Daily revenue:", daily_revenue)
    print("Three-day rolling averages:")
    print(rolling_means)
    print("Top product indices:", top_indices)
    print("Top product sales:", product_totals[top_indices])


if __name__ == "__main__":
    main()
