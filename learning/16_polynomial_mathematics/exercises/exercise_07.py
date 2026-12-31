"""Exercise 07: Comparing polynomial degrees."""

import numpy as np
from numpy.polynomial import Polynomial


def rmse(actual, predicted):
    return float(np.sqrt(np.mean((actual - predicted) ** 2)))


def main():
    rng = np.random.default_rng(37)

    x = np.linspace(-3, 3, 120)
    observed = 1.5 - 0.7 * x + 0.25 * x**2 + rng.normal(0, 0.25, size=x.size)

    indices = rng.permutation(x.size)
    train = indices[:90]
    test = indices[90:]

    print("Training observations:", train.size)
    print("Testing observations:", test.size)

    for degree in (1, 2, 3, 5, 8):
        model = Polynomial.fit(x[train], observed[train], deg=degree)

        train_error = rmse(observed[train], model(x[train]))
        test_error = rmse(observed[test], model(x[test]))

        print(
            f"Degree {degree}: train RMSE={train_error:.4f}, test RMSE={test_error:.4f}"
        )


if __name__ == "__main__":
    main()
