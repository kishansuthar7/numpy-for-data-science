"""Exercise 05: Binary insertion positions with searchsorted."""

import numpy as np


def main() -> None:
    sorted_prices = np.array([499, 799, 999, 1499, 1999, 2499, 3999])
    requested_prices = np.array([799, 1200, 2499, 5000])

    left_positions = np.searchsorted(sorted_prices, requested_prices, side="left")
    right_positions = np.searchsorted(sorted_prices, requested_prices, side="right")
    valid_positions = left_positions < sorted_prices.size
    exact_match = np.zeros(requested_prices.shape, dtype=bool)
    exact_match[valid_positions] = (
        sorted_prices[left_positions[valid_positions]]
        == requested_prices[valid_positions]
    )

    print("EXERCISE 05: SEARCHSORTED")
    print("Sorted price list:", sorted_prices)
    print("Requested prices:", requested_prices)
    print("Left insertion indexes:", left_positions)
    print("Right insertion indexes:", right_positions)
    print("Exact matches:", exact_match)
    print("Searching exercise completed")


if __name__ == "__main__":
    main()
