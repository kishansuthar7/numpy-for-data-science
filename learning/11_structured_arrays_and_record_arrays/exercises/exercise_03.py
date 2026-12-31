"""Exercise 03: Filter structured records using boolean conditions."""

import numpy as np


def main() -> None:
    dtype = np.dtype(
        [("order_id", "i8"), ("store", "U10"), ("units", "i4"), ("revenue", "f8")]
    )
    orders = np.array(
        [
            (501, "Jaipur", 2, 130000.0),
            (502, "Delhi", 5, 4000.0),
            (503, "Jaipur", 3, 18000.0),
            (504, "Mumbai", 1, 65000.0),
        ],
        dtype=dtype,
    )
    mask = (orders["store"] == "Jaipur") & (orders["revenue"] >= 20000)

    print("EXERCISE 03: BOOLEAN FILTERING")
    print("Selected records:", orders[mask])
    print("Selected order IDs:", orders["order_id"][mask])
    print("Selected revenue:", orders["revenue"][mask])
    print("Structured filtering completed")


if __name__ == "__main__":
    main()
