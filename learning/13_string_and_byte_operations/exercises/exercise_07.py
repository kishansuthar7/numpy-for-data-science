"""Exercise 07: Compare strings and create vectorized classifications."""

import numpy as np


def main() -> None:
    products = np.array(["LAPTOP", "MOUSE", "KEYBOARD", "MONITOR", "WEBCAM"])
    accessory_mask = np.isin(products, ["MOUSE", "KEYBOARD", "WEBCAM"])
    category = np.where(accessory_mask, "ACCESSORY", "COMPUTER")
    exact_mouse = np.strings.equal(products, "MOUSE")
    contains_board = np.strings.find(products, "BOARD") >= 0

    print("EXERCISE 07: STRING COMPARISON")
    print("Products:", products)
    print("Accessory mask:", accessory_mask)
    print("Categories:", category)
    print("Exactly MOUSE:", exact_mouse)
    print("Contains BOARD:", contains_board)
    print("String comparison completed")


if __name__ == "__main__":
    main()
