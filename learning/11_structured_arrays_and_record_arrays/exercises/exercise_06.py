"""Exercise 06: Create and access nested structured fields."""

import numpy as np


def main() -> None:
    dtype = np.dtype(
        [
            ("order_id", "i8"),
            ("customer", [("customer_id", "i8"), ("segment", "U12")]),
            ("amount", "f8"),
        ]
    )
    orders = np.array(
        [
            (1001, (501, "Retail"), 15000.0),
            (1002, (502, "Business"), 45000.0),
        ],
        dtype=dtype,
    )

    print("EXERCISE 06: NESTED STRUCTURED DATA")
    print("Orders:", orders)
    print("Nested customer IDs:", orders["customer"]["customer_id"])
    print("Nested customer segments:", orders["customer"]["segment"])
    print("Amounts:", orders["amount"])
    print("Nested structured dtype completed")


if __name__ == "__main__":
    main()
