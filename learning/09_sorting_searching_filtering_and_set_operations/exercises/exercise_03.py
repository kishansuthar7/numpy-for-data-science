"""Exercise 03: Rank values with argsort while preserving alignment."""

import numpy as np


def main() -> None:
    products = np.array(["Laptop", "Mouse", "Keyboard", "Monitor", "Webcam"])
    units_sold = np.array([42, 180, 95, 37, 125])
    revenue = np.array([2730000, 144000, 237500, 444000, 312500])

    ascending_order = np.argsort(revenue, kind="stable")
    descending_order = np.argsort(-revenue, kind="stable")

    print("EXERCISE 03: ARGSORT RANKING")
    print("Ascending product ranking:", products[ascending_order])
    print("Descending product ranking:", products[descending_order])
    print("Revenue descending:", revenue[descending_order])
    print("Units sold in same order:", units_sold[descending_order])
    print("Ranking exercise completed")


if __name__ == "__main__":
    main()
