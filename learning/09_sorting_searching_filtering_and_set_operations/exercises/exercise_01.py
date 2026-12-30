"""Exercise 01: Sorting arrays and understanding axis behaviour."""

import numpy as np


def main() -> None:
    values = np.array([42, 15, 30, 8, 23, 15])
    matrix = np.array([[9, 2, 7], [4, 8, 1], [6, 3, 5]])

    print("EXERCISE 01: SORTING")
    print("Original values:", values)
    print("Sorted copy:", np.sort(values))
    print("Original remains unchanged:", values)
    print("Descending:", np.sort(values)[::-1])
    print("Column-wise sort:\n", np.sort(matrix, axis=0))
    print("Row-wise sort:\n", np.sort(matrix, axis=1))

    in_place = values.copy()
    in_place.sort(kind="stable")
    print("In-place sorted array:", in_place)
    print("Sorting exercise completed")


if __name__ == "__main__":
    main()
