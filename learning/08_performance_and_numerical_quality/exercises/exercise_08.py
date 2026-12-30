"""Exercise 08: Integrated Retail Numerical Quality Dashboard."""

from statistics import median
from time import perf_counter

import numpy as np


def validate_inputs(
    sales: np.ndarray,
    prices: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """Validate the retail dataset."""
    sales_array = np.asarray(sales)
    prices_array = np.asarray(prices)

    if sales_array.ndim != 2 or sales_array.size == 0:
        raise ValueError("Sales must be a non-empty matrix.")
    if prices_array.ndim != 1 or prices_array.size != sales_array.shape[1]:
        raise ValueError("Price vector must match the product columns.")
    if not np.issubdtype(sales_array.dtype, np.number):
        raise ValueError("Sales must be numeric.")
    if not np.issubdtype(prices_array.dtype, np.number):
        raise ValueError("Prices must be numeric.")
    if np.issubdtype(sales_array.dtype, np.complexfloating):
        raise ValueError("Sales must be real numbers.")
    if np.issubdtype(prices_array.dtype, np.complexfloating):
        raise ValueError("Prices must be real numbers.")

    sales_array = sales_array.astype(np.float64)
    prices_array = prices_array.astype(np.float64)

    if not np.all(np.isfinite(sales_array)) or not np.all(np.isfinite(prices_array)):
        raise ValueError("Inputs must be finite.")
    if np.any(sales_array < 0) or np.any(prices_array <= 0):
        raise ValueError("Sales must be non-negative and prices positive.")

    return sales_array, prices_array


def loop_revenue(sales: np.ndarray, prices: np.ndarray) -> np.ndarray:
    """Calculate revenue using Python loops."""
    output = np.zeros(sales.shape, dtype=np.float64)

    for row in range(sales.shape[0]):
        for column in range(sales.shape[1]):
            output[row, column] = sales[row, column] * prices[column]

    return output


def vectorized_revenue(sales: np.ndarray, prices: np.ndarray) -> np.ndarray:
    """Calculate revenue using broadcasting."""
    return sales * prices[np.newaxis, :]


def measure_median(function, repeats: int = 5) -> float:
    """Return median runtime after a warm-up."""
    function()
    durations = []

    for _ in range(repeats):
        start = perf_counter()
        function()
        durations.append(perf_counter() - start)

    return median(durations)


def main() -> None:
    stores = np.array(["Jaipur", "Delhi", "Mumbai"])
    products = np.array(["Laptop", "Mouse", "Keyboard", "Monitor"])

    raw_sales = np.array(
        [
            [120, 200, 150, 80],
            [140, 180, 170, 90],
            [110, 220, 160, 100],
        ]
    )
    raw_prices = np.array([65000, 800, 2500, 12000])

    sales, prices = validate_inputs(raw_sales, raw_prices)

    loop_result = loop_revenue(sales, prices)
    vector_result = vectorized_revenue(sales, prices)
    equivalent = np.allclose(loop_result, vector_result)

    benchmark_sales = np.tile(sales, (1000, 1))

    loop_time = measure_median(lambda: loop_revenue(benchmark_sales, prices))
    vector_time = measure_median(lambda: vectorized_revenue(benchmark_sales, prices))

    store_totals = np.sum(vector_result, axis=1, dtype=np.float64)
    product_totals = np.sum(vector_result, axis=0, dtype=np.float64)

    print("=" * 65)
    print("             NUMERICAL QUALITY REPORT")
    print("=" * 65)

    print("\nDATA VALIDATION")
    print("Sales shape:", sales.shape)
    print("Prices shape:", prices.shape)
    print("Sales dtype:", sales.dtype)
    print("All inputs finite:", np.all(np.isfinite(sales)))

    print("\nPERFORMANCE")
    print(f"Loop median: {loop_time:.8f} seconds")
    print(f"Vectorized median: {vector_time:.8f} seconds")
    print("Results equivalent:", equivalent)

    if vector_time > 0:
        print(f"Observed speed ratio: {loop_time / vector_time:.2f}x")

    print("\nMEMORY")
    print("Sales matrix bytes:", sales.nbytes)
    print("Revenue matrix bytes:", vector_result.nbytes)

    print("\nSTORE REVENUE")
    for store, total in zip(stores, store_totals, strict=True):
        print(f"{store}: Rs. {total:,.2f}")

    print("\nPRODUCT REVENUE")
    for product, total in zip(products, product_totals, strict=True):
        print(f"{product}: Rs. {total:,.2f}")

    print("\nNUMERICAL CHECKS")
    print("Revenue all finite:", np.all(np.isfinite(vector_result)))
    print(
        "Maximum loop/vectorized difference:",
        np.max(np.abs(loop_result - vector_result)),
    )
    print(f"Total revenue: Rs. {np.sum(vector_result):,.2f}")

    print("\n" + "=" * 65)
    print("DASHBOARD COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    main()
