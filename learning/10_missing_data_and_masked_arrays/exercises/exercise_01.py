"""Exercise 01: Detect NaN and non-finite numeric values."""

import numpy as np


def main() -> None:
    readings = np.array([18.5, np.nan, 20.1, np.inf, -np.inf, 19.7, np.nan])
    missing_mask = np.isnan(readings)
    finite_mask = np.isfinite(readings)

    print("EXERCISE 01: MISSING-VALUE DETECTION")
    print("Readings:", readings)
    print("NaN mask:", missing_mask)
    print("NaN count:", np.count_nonzero(missing_mask))
    print("Finite mask:", finite_mask)
    print("Finite readings:", readings[finite_mask])
    print("Non-finite count:", np.count_nonzero(~finite_mask))
    print("Missing-value detection completed")


if __name__ == "__main__":
    main()
