"""Exercise 05: Mask invalid observations with numpy.ma."""

import numpy as np


def main() -> None:
    temperatures = np.array([21.5, np.nan, 22.0, np.inf, 20.5])
    masked_temperatures = np.ma.masked_invalid(temperatures)
    valid_mean = np.ma.mean(masked_temperatures)
    filled = masked_temperatures.filled(np.nan)

    print("EXERCISE 05: MASKED ARRAYS")
    print("Original readings:", temperatures)
    print("Masked readings:", masked_temperatures)
    print("Mask:", np.ma.getmaskarray(masked_temperatures))
    print("Masked mean:", valid_mean)
    print("Filled array:", filled)
    print("Original unchanged:", np.isnan(temperatures[1]))
    print("Masked-array operations completed")


if __name__ == "__main__":
    main()
