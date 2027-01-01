"""Module 17: Advanced NumPy Operations."""

from __future__ import annotations

import numpy as np


def finite_vector(values: object, name: str) -> np.ndarray:
    """Return a validated, non-empty, finite, real numeric vector."""
    try:
        array = np.asarray(values)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name} must contain real numeric values.") from exc

    if not np.issubdtype(array.dtype, np.number) or np.issubdtype(
        array.dtype, np.complexfloating
    ):
        raise ValueError(f"{name} must contain real numeric values.")

    if array.ndim != 1 or array.size == 0:
        raise ValueError(f"{name} must be a non-empty 1D array.")

    with np.errstate(over="ignore", invalid="ignore"):
        array = array.astype(np.float64, copy=False)

    if not np.isfinite(array).all():
        raise ValueError(f"{name} must contain finite values.")

    return array


def rolling_mean(values: object, window: int) -> np.ndarray:
    """Calculate rolling means using sliding_window_view."""
    array = finite_vector(values, "values")

    if (
        isinstance(window, (bool, np.bool_))
        or not isinstance(window, (int, np.integer))
        or window <= 0
    ):
        raise ValueError("window must be a positive integer.")

    if window > array.size:
        raise ValueError("window cannot exceed the input length.")

    windows = np.lib.stride_tricks.sliding_window_view(
        array,
        window_shape=int(window),
    )

    return windows.mean(axis=-1)


def aggregate_by_group(
    values: object,
    group_ids: object,
    group_count: int,
) -> np.ndarray:
    """Aggregate values while correctly handling repeated group IDs."""
    data = finite_vector(values, "values")
    groups = np.asarray(group_ids)

    if groups.ndim != 1 or groups.size != data.size:
        raise ValueError("group_ids must match the values shape.")

    if not np.issubdtype(groups.dtype, np.integer):
        raise ValueError("group_ids must contain integers.")

    if (
        isinstance(group_count, (bool, np.bool_))
        or not isinstance(group_count, (int, np.integer))
        or group_count <= 0
    ):
        raise ValueError("group_count must be a positive integer.")

    if np.any(groups < 0) or np.any(groups >= group_count):
        raise ValueError("Every group ID must be in the valid group range.")

    totals = np.zeros(int(group_count), dtype=np.float64)
    np.add.at(totals, groups, data)

    return totals


def top_k_indices(scores: object, k: int) -> np.ndarray:
    """Return indices of the k highest values in descending order."""
    values = finite_vector(scores, "scores")

    if (
        isinstance(k, (bool, np.bool_))
        or not isinstance(k, (int, np.integer))
        or k <= 0
        or k > values.size
    ):
        raise ValueError("k must be a positive integer no larger than size.")

    candidates = np.argpartition(values, -int(k))[-int(k) :]
    ordering = np.argsort(values[candidates])[::-1]

    return candidates[ordering]


def main() -> None:
    print("=" * 70)
    print("MODULE 17: ADVANCED NUMPY OPERATIONS")
    print("=" * 70)

    # ------------------------------------------------------------
    # 1. Universal function methods
    # ------------------------------------------------------------
    print("\n1. UNIVERSAL FUNCTION METHODS")

    values = np.array([2, 3, 4, 5])

    print("Input:", values)
    print("Add reduce:", np.add.reduce(values))
    print("Add accumulate:", np.add.accumulate(values))
    print("Add reduceat:", np.add.reduceat(values, [0, 2]))
    print("Multiply outer:\n", np.multiply.outer([2, 3], [4, 5]))

    # ------------------------------------------------------------
    # 2. Repeated-index aggregation
    # ------------------------------------------------------------
    print("\n2. REPEATED-INDEX AGGREGATION")

    group_ids = np.array([0, 0, 1, 2, 1, 0])
    sales = np.array([10, 20, 15, 8, 25, 5])

    group_totals = aggregate_by_group(
        sales,
        group_ids,
        group_count=3,
    )

    print("Product group IDs:", group_ids)
    print("Sales:", sales)
    print("Group totals:", group_totals)

    # ------------------------------------------------------------
    # 3. Advanced broadcasting
    # ------------------------------------------------------------
    print("\n3. ADVANCED BROADCASTING")

    temperatures = np.array([[20], [25], [30]])
    corrections = np.array([-1, 0, 1])

    corrected = temperatures + corrections

    print("Original readings:\n", temperatures)
    print("Calibration corrections:", corrections)
    print("Corrected readings:\n", corrected)
    print("Output shape:", corrected.shape)

    # ------------------------------------------------------------
    # 4. Einstein summation
    # ------------------------------------------------------------
    print("\n4. EINSTEIN SUMMATION")

    first = np.array([1, 2, 3])
    second = np.array([4, 5, 6])

    print("Dot product:", np.einsum("i,i->", first, second))
    print("Outer product:\n", np.einsum("i,j->ij", first, second))

    matrix_a = np.array([[1, 2], [3, 4]])
    matrix_b = np.array([[5, 6], [7, 8]])

    matrix_result = np.einsum(
        "ij,jk->ik",
        matrix_a,
        matrix_b,
        optimize=True,
    )

    print("Matrix multiplication:\n", matrix_result)

    # Batch matrix multiplication.
    batch_a = np.arange(8).reshape(2, 2, 2)
    batch_b = np.broadcast_to(np.eye(2), (2, 2, 2))

    batch_result = np.einsum(
        "bij,bjk->bik",
        batch_a,
        batch_b,
        optimize=True,
    )

    print("Batch matrix result:\n", batch_result)

    # ------------------------------------------------------------
    # 5. Sliding window views
    # ------------------------------------------------------------
    print("\n5. SLIDING WINDOW VIEWS")

    daily_sales = np.array([10, 12, 14, 13, 15, 16, 18])

    windows = np.lib.stride_tricks.sliding_window_view(
        daily_sales,
        window_shape=3,
    )

    averages = rolling_mean(daily_sales, window=3)

    print("Daily sales:", daily_sales)
    print("Three-day windows:\n", windows)
    print("Three-day rolling averages:", averages)

    # ------------------------------------------------------------
    # 6. Top-k selection
    # ------------------------------------------------------------
    print("\n6. TOP-K SELECTION")

    product_scores = np.array([2.4, 5.1, 3.3, 8.2, 6.4])

    best_indices = top_k_indices(product_scores, k=3)

    print("Product scores:", product_scores)
    print("Top product indices:", best_indices)
    print("Top product scores:", product_scores[best_indices])

    # ------------------------------------------------------------
    # 7. take_along_axis and put_along_axis
    # ------------------------------------------------------------
    print("\n7. AXIS-BASED GATHER AND UPDATE")

    matrix = np.array([[4, 1, 3], [8, 5, 7]])

    sorted_indices = np.argsort(matrix, axis=1)

    sorted_values = np.take_along_axis(
        matrix,
        sorted_indices,
        axis=1,
    )

    print("Original matrix:\n", matrix)
    print("Sorted indices:\n", sorted_indices)
    print("Sorted values:\n", sorted_values)

    replacement = matrix.copy()

    np.put_along_axis(
        replacement,
        sorted_indices[:, :1],
        -1,
        axis=1,
    )

    print("Updated smallest entries:\n", replacement)

    # ------------------------------------------------------------
    # 8. apply_along_axis and vectorize
    # ------------------------------------------------------------
    print("\n8. APPLY ALONG AXIS")

    measurements = np.array(
        [
            [10, 20, 30],
            [12, 22, 32],
            [14, 24, 34],
        ]
    )

    column_means = np.apply_along_axis(
        np.mean,
        axis=0,
        arr=measurements,
    )

    print("Measurement matrix:\n", measurements)
    print("Column means:", column_means)

    # np.vectorize is convenient, but is not a speed optimization.
    converter = np.vectorize(lambda celsius: celsius * 9 / 5 + 32)

    fahrenheit = converter(np.array([0, 20, 30]))

    print("Fahrenheit values:", fahrenheit)

    # ------------------------------------------------------------
    # 9. Integrated retail sales intelligence
    # ------------------------------------------------------------
    print("\n9. RETAIL SALES INTELLIGENCE")

    # Rows represent days.
    # Columns represent products.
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

    product_totals = daily_units.sum(axis=0)

    daily_revenue = np.einsum(
        "dp,p->d",
        daily_units,
        prices,
    )

    product_windows = np.lib.stride_tricks.sliding_window_view(
        daily_units,
        window_shape=3,
        axis=0,
    )

    rolling_product_sales = product_windows.mean(axis=-1)

    top_products = top_k_indices(product_totals, k=2)

    print("Units sold per product:", product_totals)
    print("Daily revenue:", daily_revenue)
    print("Three-day average sales by product:\n", rolling_product_sales)
    print("Top two product indices:", top_products)
    print("Top two product sales:", product_totals[top_products])

    print("\nMODULE 17 EXAMPLE COMPLETED")


if __name__ == "__main__":
    main()
