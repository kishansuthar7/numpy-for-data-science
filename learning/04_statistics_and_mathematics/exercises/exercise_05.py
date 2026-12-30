"""Exercise 05: Percentiles and Quantiles."""

import numpy as np


def main() -> None:
    sales = np.array(
        [
            [120, 135, 150, 145, 160, 180],
            [200, 220, 210, 250, 260, 280],
            [150, 160, 170, 180, 190, 210],
            [80, 90, 85, 100, 110, 120],
        ]
    )

    flattened_sales = sales.flatten()

    print("EXERCISE 05: PERCENTILES AND QUANTILES")
    print("-" * 50)

    for percentile in [25, 50, 75]:
        value = np.percentile(flattened_sales, percentile)
        print(f"{percentile}th percentile: {value:.2f}")

    quantiles = np.quantile(
        flattened_sales,
        [0.10, 0.25, 0.50, 0.75, 0.90],
    )

    print("\nQuantiles:")
    for q, value in zip([0.10, 0.25, 0.50, 0.75, 0.90], quantiles, strict=False):
        print(f"{q:.0%} quantile: {value:.2f}")

    q1 = np.percentile(flattened_sales, 25)
    q3 = np.percentile(flattened_sales, 75)
    iqr = q3 - q1

    print("\nFirst quartile (Q1):", q1)
    print("Third quartile (Q3):", q3)
    print("Interquartile range (IQR):", iqr)
    print("Median:", np.median(flattened_sales))
    print("Mean:", np.mean(flattened_sales))

    print(
        "\nInterpretation: The IQR represents the spread of the "
        "middle 50% of the sales observations."
    )


if __name__ == "__main__":
    main()
