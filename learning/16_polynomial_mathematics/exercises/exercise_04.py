"""Exercise 04: Integration."""

from numpy.polynomial import Polynomial


def main():
    production_rate = Polynomial([2, 3])
    cumulative = production_rate.integ()

    start = 1.0
    end = 4.0

    total = cumulative(end) - cumulative(start)

    print("Production rate:", production_rate)
    print("Antiderivative:", cumulative)
    print("Accumulated production:", total)


if __name__ == "__main__":
    main()
