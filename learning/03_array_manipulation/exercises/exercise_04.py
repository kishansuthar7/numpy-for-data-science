"""Exercise 04: Concatenate."""

import numpy as np


def main():
    january = np.array(
        [
            [100, 200],
            [150, 250],
        ]
    )

    february = np.array(
        [
            [120, 220],
            [170, 270],
        ]
    )

    print("January:\n", january)
    print("\nFebruary:\n", february)

    # 1. Concatenate along rows.
    row_result = np.concatenate((january, february), axis=0)
    print("\nAxis 0:\n", row_result)

    # 2. Concatenate along columns.
    column_result = np.concatenate((january, february), axis=1)
    print("\nAxis 1:\n", column_result)

    # 3. Concatenate three arrays.
    march = np.array(
        [
            [130, 230],
            [180, 280],
        ]
    )

    three_months = np.concatenate(
        (january, february, march),
        axis=0,
    )

    print("\nThree months:\n", three_months)

    # 4. Check dimensions.
    print("\nResult shape:", three_months.shape)


if __name__ == "__main__":
    main()
