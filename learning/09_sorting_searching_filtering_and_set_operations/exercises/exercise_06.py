"""Exercise 06: Multi-key ordering with lexsort."""

import numpy as np


def main() -> None:
    stores = np.array(["JAI", "DEL", "DEL", "JAI", "JAI", "DEL"])
    revenue = np.array([1200, 2200, 1200, 900, 2200, 1500])
    transaction_ids = np.array([105, 101, 103, 102, 104, 106])

    # Last key is primary: store ascending, revenue descending, ID ascending.
    order = np.lexsort((transaction_ids, -revenue, stores))

    print("EXERCISE 06: LEXSORT")
    for index in order:
        print(
            f"Store={stores[index]} | Revenue={revenue[index]} | "
            f"Transaction={transaction_ids[index]}"
        )
    print("Multi-key sorting completed")


if __name__ == "__main__":
    main()
