"""Exercise 04: Partition and re-partition compound product identifiers."""

import numpy as np


def main() -> None:
    identifiers = np.array(
        ["RETAIL-JAI-LAP-1001", "RETAIL-DEL-MOU-1002", "RETAIL-MUM-KEY-1003"]
    )
    first = np.strings.partition(identifiers, "-")
    last = np.strings.rpartition(identifiers, "-")

    print("EXERCISE 04: PARTITION")
    print("Original identifiers:", identifiers)
    print("Prefix:", first[0])
    print("First separator:", first[1])
    print("Remaining identifier:", first[2])
    print("Final transaction numbers:", last[2])
    print("Identifier partition completed")


if __name__ == "__main__":
    main()
