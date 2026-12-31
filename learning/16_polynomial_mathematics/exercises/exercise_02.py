"""Exercise 02: Polynomial arithmetic."""

from numpy.polynomial import Polynomial


def main():
    p = Polynomial([2, 1])
    q = Polynomial([1, 3, 2])

    print("p:", p)
    print("q:", q)
    print("Addition:", p + q)
    print("Subtraction:", p - q)
    print("Multiplication:", p * q)
    print("Product at x=2:", (p * q)(2))


if __name__ == "__main__":
    main()
