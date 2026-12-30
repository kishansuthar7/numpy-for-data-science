"""Exercise 04: Input Validation and Edge Cases."""

import numpy as np


def validate_sales(
    sales: np.ndarray,
    prices: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """Validate sales and price arrays before revenue calculations."""
    sales_array = np.asarray(sales)
    prices_array = np.asarray(prices)

    if sales_array.ndim != 2:
        raise ValueError("Sales must be two-dimensional.")
    if prices_array.ndim != 1:
        raise ValueError("Prices must be one-dimensional.")
    if sales_array.shape[1] != prices_array.size:
        raise ValueError("Sales columns and price count must match.")

    for name, array in (("Sales", sales_array), ("Prices", prices_array)):
        if not np.issubdtype(array.dtype, np.number):
            raise ValueError(f"{name} must be numeric.")
        if np.issubdtype(array.dtype, np.complexfloating):
            raise ValueError(f"{name} must contain real values.")

    sales_array = sales_array.astype(np.float64)
    prices_array = prices_array.astype(np.float64)

    if not np.all(np.isfinite(sales_array)):
        raise ValueError("Sales must be finite.")
    if not np.all(np.isfinite(prices_array)):
        raise ValueError("Prices must be finite.")
    if np.any(sales_array < 0):
        raise ValueError("Sales cannot be negative.")
    if np.any(prices_array <= 0):
        raise ValueError("Prices must be positive.")

    return sales_array, prices_array


def check_invalid_case(
    label: str,
    sales: np.ndarray,
    prices: np.ndarray,
) -> None:
    """Confirm that invalid input is rejected."""
    try:
        validate_sales(sales, prices)
    except ValueError as error:
        print(f"{label}: rejected ({error})")
    else:
        raise AssertionError(f"{label} should have been rejected.")


def main() -> None:
    valid_sales = np.array([[10, 20], [15, 25]])
    valid_prices = np.array([100, 200])

    checked_sales, checked_prices = validate_sales(valid_sales, valid_prices)

    print("EXERCISE 04: INPUT VALIDATION")
    print("-" * 50)
    print("Valid sales shape:", checked_sales.shape)
    print("Valid price shape:", checked_prices.shape)

    check_invalid_case("Wrong sales dimensions", np.array([10, 20]), valid_prices)
    check_invalid_case(
        "Mismatched product count",
        np.array([[10, 20, 30]]),
        valid_prices,
    )
    check_invalid_case("Negative sales", np.array([[10, -2]]), valid_prices)
    check_invalid_case("NaN sales", np.array([[10, np.nan]]), valid_prices)
    check_invalid_case("Infinite price", valid_sales, np.array([100, np.inf]))
    check_invalid_case("Zero price", valid_sales, np.array([100, 0]))

    print("\nInput validation completed")


if __name__ == "__main__":
    main()
