"""Exercise 01: Polynomial representation and evaluation."""

from numpy.polynomial import Polynomial


def main():
    p = Polynomial([4, -2, 3])
    inputs = [0, 1, 2, 3]

    print("Polynomial:", p)
    print("Value at x=2:", p(2))
    print("Multiple evaluations:", p(inputs))


if __name__ == "__main__":
    main()
