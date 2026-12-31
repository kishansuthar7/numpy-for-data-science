"""Exercise 08: End-to-end sensor calibration."""

import numpy as np
from numpy.polynomial import Polynomial


def main():
    rng = np.random.default_rng(55)

    sensor = np.linspace(5, 45, 60)
    reference = 1.8 + 0.96 * sensor + 0.0015 * sensor**2

    observed = reference + rng.normal(0, 0.35, size=sensor.size)

    order = rng.permutation(sensor.size)
    train = order[:45]
    test = order[45:]

    model = Polynomial.fit(sensor[train], observed[train], deg=2)

    predictions = model(sensor[test])

    test_rmse = np.sqrt(np.mean((observed[test] - predictions) ** 2))

    new_readings = np.array([10.0, 20.0, 30.0, 40.0])

    print("Calibration model:", model)
    print("Test RMSE:", round(float(test_rmse), 4))
    print("Sensor readings:", new_readings)
    print("Estimated reference values:", model(new_readings))


if __name__ == "__main__":
    main()
