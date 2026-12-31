"""Exercise 05: Root finding."""

import numpy as np
from numpy.polynomial import Polynomial


def main():
    p = Polynomial([6, -5, 1])
    roots = p.roots()

    print("Polynomial:", p)
    print("Roots:", roots)
    print("Values at roots:", p(roots))

    real_roots = roots[np.isclose(roots.imag, 0)].real
    print("Real roots:", real_roots)


if __name__ == "__main__":
    main()
