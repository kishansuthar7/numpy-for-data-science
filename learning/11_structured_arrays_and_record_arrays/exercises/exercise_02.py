"""Exercise 02: Access individual fields and select multiple fields."""

import numpy as np


def main() -> None:
    dtype = np.dtype([("id", "i4"), ("product", "U12"), ("price", "f8")])
    inventory = np.array(
        [(1, "Laptop", 65000.0), (2, "Mouse", 800.0), (3, "Monitor", 12000.0)],
        dtype=dtype,
    )

    print("EXERCISE 02: FIELD ACCESS")
    print("Products:", inventory["product"])
    print("Prices:", inventory["price"])
    print("Selected records:", inventory[["id", "product"]])
    print("Field access completed")


if __name__ == "__main__":
    main()
