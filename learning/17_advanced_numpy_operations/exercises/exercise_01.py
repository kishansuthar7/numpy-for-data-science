"""Exercise 01: Advanced universal function methods."""

import numpy as np


def main():
    values = np.array([2, 3, 4, 5])

    print("Input:", values)
    print("Reduction:", np.add.reduce(values))
    print("Accumulation:", np.add.accumulate(values))
    print("Segment reduction:", np.add.reduceat(values, [0, 2]))
    print("Outer multiplication:")
    print(np.multiply.outer([2, 3], [4, 5]))


if __name__ == "__main__":
    main()
