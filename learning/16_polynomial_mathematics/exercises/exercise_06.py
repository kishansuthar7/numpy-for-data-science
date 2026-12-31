"""Exercise 06: Polynomial fitting."""

import numpy as np
from numpy.polynomial import Polynomial


def main():
    rng = np.random.default_rng(21)

    x = np.linspace(0, 8, 25)
    actual = 3.0 + 1.2 * x + 0.15 * x**2
    observed = actual + rng.normal(0, 0.2, size=x.size)

    model = Polynomial.fit(x, observed, deg=2)
    predictions = model(x)

    rmse = np.sqrt(np.mean((observed - predictions) ** 2))

    print("Fitted model:", model)
    print("Model domain:", model.domain)
    print("Training RMSE:", round(float(rmse), 4))
    print("First five predictions:", predictions[:5])


if __name__ == "__main__":
    main()
