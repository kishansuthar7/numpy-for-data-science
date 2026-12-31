"""Exercise 06: Broadcasting and axis-based selection."""

import numpy as np


def main():
    temperatures = np.array([[20], [25], [30]])
    corrections = np.array([-1, 0, 1])

    corrected = temperatures + corrections

    print("Original temperatures:")
    print(temperatures)
    print("Calibration corrections:", corrections)
    print("Corrected temperatures:")
    print(corrected)

    matrix = np.array([[4, 1, 3], [8, 5, 7]])

    indices = np.argsort(matrix, axis=1)

    sorted_values = np.take_along_axis(
        matrix,
        indices,
        axis=1,
    )

    print("Sorted indices:")
    print(indices)
    print("Sorted values:")
    print(sorted_values)

    updated = matrix.copy()

    np.put_along_axis(
        updated,
        indices[:, :1],
        -1,
        axis=1,
    )

    print("Updated matrix:")
    print(updated)


if __name__ == "__main__":
    main()
