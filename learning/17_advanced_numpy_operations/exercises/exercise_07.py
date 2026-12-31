"""Exercise 07: Applying functions along an array axis."""

import numpy as np


def main():
    measurements = np.array(
        [
            [10, 20, 30],
            [12, 22, 32],
            [14, 24, 34],
            [16, 26, 36],
        ]
    )

    column_means = np.apply_along_axis(
        np.mean,
        axis=0,
        arr=measurements,
    )

    column_ranges = np.apply_along_axis(
        np.ptp,
        axis=0,
        arr=measurements,
    )

    print("Measurements:")
    print(measurements)
    print("Column means:", column_means)
    print("Column ranges:", column_ranges)

    # np.vectorize is convenient, but not a speed optimization.
    converter = np.vectorize(lambda celsius: celsius * 9 / 5 + 32)

    fahrenheit = converter(np.array([0, 20, 30]))

    print("Fahrenheit:", fahrenheit)


if __name__ == "__main__":
    main()
