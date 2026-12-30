"""Exercise 02: Memory Usage and NumPy Data Types."""

import sys

import numpy as np


def main() -> None:
    values64 = np.linspace(0, 1, 10_000, dtype=np.float64)
    values32 = values64.astype(np.float32)
    values_int = np.arange(10_000, dtype=np.int64)

    python_values = values64.tolist()
    list_bytes = sys.getsizeof(python_values) + sum(
        sys.getsizeof(value) for value in python_values
    )

    print("EXERCISE 02: MEMORY COMPARISON")
    print("-" * 50)
    print("float64 array bytes:", values64.nbytes)
    print("float32 array bytes:", values32.nbytes)
    print("int64 array bytes:", values_int.nbytes)
    print("Estimated Python list bytes:", list_bytes)

    print("\nDtype information:")
    print("float64:", values64.dtype)
    print("float32:", values32.dtype)
    print("int64:", values_int.dtype)

    print("\nMemory comparison")
    print(f"float32 uses {values32.nbytes / values64.nbytes:.2%} of float64 storage.")
    print(
        "Note: ndarray.nbytes reports element storage. "
        "The Python list estimate includes its container and float objects."
    )


if __name__ == "__main__":
    main()
