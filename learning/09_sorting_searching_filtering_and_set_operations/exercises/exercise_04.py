"""Exercise 04: Select top-K values efficiently with argpartition."""

import numpy as np


def top_k_indices(values: np.ndarray, k: int) -> np.ndarray:
    """Return indexes of the k largest 1D values, ordered descending."""
    array = np.asarray(values)
    if array.ndim != 1 or array.size == 0:
        raise ValueError("values must be a non-empty one-dimensional array")
    if not np.issubdtype(array.dtype, np.number) or np.issubdtype(
        array.dtype, np.complexfloating
    ):
        raise TypeError("values must contain real numeric data")
    if not isinstance(k, (int, np.integer)) or isinstance(k, (bool, np.bool_)):
        raise TypeError("k must be an integer")
    if not 1 <= k <= array.size:
        raise ValueError("k must be between 1 and the number of values")

    candidate_indices = np.argpartition(array, array.size - k)[-k:]
    local_order = np.argsort(-array[candidate_indices], kind="stable")
    return candidate_indices[local_order]


def main() -> None:
    product_names = np.array(
        ["Laptop", "Mouse", "Keyboard", "Monitor", "Webcam", "Tablet"]
    )
    revenue = np.array([65000, 3200, 5000, 24000, 7500, 18000])

    indices = top_k_indices(revenue, 3)

    print("EXERCISE 04: TOP-K SELECTION")
    print("Top transaction indexes:", indices)
    print("Top products:", product_names[indices])
    print("Top revenue:", revenue[indices])
    print("Top-K selection completed")


if __name__ == "__main__":
    main()
