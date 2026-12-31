"""Exercise 04: Sort structured records using named fields."""

import numpy as np


def main() -> None:
    dtype = np.dtype([("product", "U12"), ("store", "U10"), ("revenue", "f8")])
    sales = np.array(
        [
            ("Laptop", "Jaipur", 130000.0),
            ("Mouse", "Delhi", 4000.0),
            ("Monitor", "Jaipur", 12000.0),
            ("Keyboard", "Delhi", 18000.0),
        ],
        dtype=dtype,
    )

    sorted_records = np.sort(sales, order=["store", "revenue"], kind="stable")
    descending_indices = np.argsort(-sales["revenue"], kind="stable")

    print("EXERCISE 04: STRUCTURED SORTING")
    print("Store and revenue order:", sorted_records)
    print("Revenue descending:", sales[descending_indices])
    print("Structured sorting completed")


if __name__ == "__main__":
    main()
