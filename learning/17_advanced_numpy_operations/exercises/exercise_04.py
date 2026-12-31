"""Exercise 04: Sliding windows and rolling statistics."""

import numpy as np


def main():
    daily_sales = np.array([10, 12, 14, 13, 15, 16, 18, 20])

    windows = np.lib.stride_tricks.sliding_window_view(
        daily_sales,
        window_shape=3,
    )

    print("Daily sales:", daily_sales)
    print("Three-day windows:")
    print(windows)
    print("Rolling mean:", windows.mean(axis=-1))
    print("Rolling maximum:", windows.max(axis=-1))
    print("Rolling minimum:", windows.min(axis=-1))


if __name__ == "__main__":
    main()
