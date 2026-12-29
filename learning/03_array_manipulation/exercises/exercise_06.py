"""Exercise 06: Split and Array Split."""

import numpy as np


def main():
    data = np.arange(1, 13)

    print("Original:", data)

    # 1. Split into three equal parts.
    equal_parts = np.split(data, 3)

    print("\nEqual split:")
    for part in equal_parts:
        print(part)

    # 2. Split into five approximately equal parts.
    unequal_parts = np.array_split(data, 5)

    print("\nUnequal split:")
    for part in unequal_parts:
        print(part)

    # 3. Split at specified positions.
    custom_parts = np.split(data, [3, 7])

    print("\nCustom split:")
    for part in custom_parts:
        print(part)

    # 4. Split a 2D array along rows.
    matrix = np.arange(1, 13).reshape(4, 3)

    row_parts = np.split(matrix, 2, axis=0)

    print("\nRow split:")
    for part in row_parts:
        print(part)

    # 5. Split along columns.
    column_parts = np.split(matrix, 3, axis=1)

    print("\nColumn split:")
    for part in column_parts:
        print(part)


if __name__ == "__main__":
    main()
