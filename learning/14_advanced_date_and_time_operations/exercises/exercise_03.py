"""Exercise 03: Perform date arithmetic and convert timedeltas."""

import numpy as np


def main() -> None:
    order_dates = np.array(
        ["2026-12-01", "2026-12-05", "2026-12-10"],
        dtype="datetime64[D]",
    )
    delivery_dates = np.array(
        ["2026-12-04", "2026-12-12", "2026-12-18"],
        dtype="datetime64[D]",
    )
    durations = delivery_dates - order_dates

    print("EXERCISE 03: DATE ARITHMETIC")
    print("Order dates:", order_dates)
    print("Delivery dates:", delivery_dates)
    print("Durations:", durations)
    print("Duration days:", durations / np.timedelta64(1, "D"))
    print("Three-day promise:", order_dates + np.timedelta64(3, "D"))
    print("Date arithmetic completed")


if __name__ == "__main__":
    main()
