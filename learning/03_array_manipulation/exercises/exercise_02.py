"""Exercise 02: Flatten vs Ravel."""

import numpy as np


def main():
    matrix = np.array(
        [
            [10, 20, 30],
            [40, 50, 60],
            [70, 80, 90],
        ]
    )

    print("Original:\n", matrix)

    # 1. Flatten the matrix.
    flattened = matrix.flatten()
    print("\nFlatten:", flattened)

    # 2. Ravel the matrix.
    raveled = matrix.ravel()
    print("Ravel:", raveled)

    # 3. Check memory sharing.
    print("\nFlatten shares memory:", np.shares_memory(matrix, flattened))

    print("Ravel shares memory:", np.shares_memory(matrix, raveled))

    # 4. Modify flattened array.
    flattened[0] = 999
    print("\nOriginal after flatten modification:\n", matrix)

    # 5. Modify raveled array.
    raveled[1] = 888
    print("\nOriginal after ravel modification:\n", matrix)

    # 6. Flatten in column-major order.
    column_major = matrix.flatten(order="F")
    print("\nColumn-major flatten:", column_major)


if __name__ == "__main__":
    main()
