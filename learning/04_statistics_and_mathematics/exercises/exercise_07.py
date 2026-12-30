"""Exercise 07: Correlation and Covariance."""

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

    correlation_matrix = np.corrcoef(sales)
    covariance_matrix = np.cov(sales)

    print("EXERCISE 07: CORRELATION AND COVARIANCE")
    print("-" * 55)

    print("\nCorrelation matrix:")
    print(correlation_matrix)

    print("\nCovariance matrix:")
    print(covariance_matrix)

    print("\nPair-wise correlations:")
    for first in range(len(products)):
        for second in range(first + 1, len(products)):
            correlation = correlation_matrix[first, second]
            print(f"{products[first]} vs {products[second]}: {correlation:.4f}")

    laptop_mouse = correlation_matrix[0, 1]
    keyboard_monitor = correlation_matrix[2, 3]

    print("\nLaptop-Mouse correlation:", laptop_mouse)
    print("Keyboard-Monitor correlation:", keyboard_monitor)

    print("\nInterpretation:")
    print("- Positive correlation: variables tend to move together.")
    print("- Negative correlation: variables tend to move oppositely.")
    print("- Near-zero correlation: weak linear relationship.")
    print("- Correlation does not establish causation.")


if __name__ == "__main__":
    main()
