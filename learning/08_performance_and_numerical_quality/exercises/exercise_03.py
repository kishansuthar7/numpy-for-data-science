"""Exercise 03: Floating-Point Precision."""

import numpy as np


def main() -> None:
    values32 = np.array([1e8, 1.0, -1e8], dtype=np.float32)
    values64 = values32.astype(np.float64)

    print("EXERCISE 03: FLOATING-POINT PRECISION")
    print("-" * 50)
    print("Original values:", values32)
    print("float32 sum:", np.sum(values32))
    print("float64 sum:", np.sum(values64))
    print(
        "float64 accumulator on float32 input:",
        np.sum(values32, dtype=np.float64),
    )

    print("\nMachine epsilon:")
    print("float32:", np.finfo(np.float32).eps)
    print("float64:", np.finfo(np.float64).eps)

    result = np.float64(0.1) + np.float64(0.2)

    print("\n0.1 + 0.2:", result)
    print("0.3:", np.float64(0.3))
    print("Exact equality:", result == np.float64(0.3))
    print("Numerically close:", np.isclose(result, 0.3))

    small_values = np.array([1e-16, 1e-12, 1e-8])

    print("\nDirect log:", np.log(1 + small_values))
    print("Stable log1p:", np.log1p(small_values))
    print("Precision comparison completed")


if __name__ == "__main__":
    main()
