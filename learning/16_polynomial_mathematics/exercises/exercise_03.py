"""Exercise 03: Differentiation."""

from numpy.polynomial import Polynomial


def main():
    position = Polynomial([5, 4, 2])

    velocity = position.deriv()
    acceleration = velocity.deriv()

    time = 3.0

    print("Position:", position)
    print("Velocity:", velocity)
    print("Acceleration:", acceleration)
    print("Position at t=3:", position(time))
    print("Velocity at t=3:", velocity(time))
    print("Acceleration at t=3:", acceleration(time))


if __name__ == "__main__":
    main()
