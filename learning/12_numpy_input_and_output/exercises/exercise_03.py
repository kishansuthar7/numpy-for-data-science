"""Exercise 03: Read missing numeric values with genfromtxt."""

import tempfile
from pathlib import Path

import numpy as np


def main() -> None:
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "incomplete.csv"
        path.write_text(
            "store,units\nJaipur,10\nDelhi,\nMumbai,7\n",
            encoding="utf-8",
        )
        values = np.genfromtxt(
            path,
            delimiter=",",
            skip_header=1,
            usecols=1,
            dtype=np.float64,
            missing_values="",
            filling_values=np.nan,
        )
        masked = np.genfromtxt(
            path,
            delimiter=",",
            skip_header=1,
            usecols=1,
            dtype=np.float64,
            missing_values="",
            usemask=True,
        )

        print("EXERCISE 03: GENFROMTXT")
        print("Parsed values:", values)
        print("NaN count:", np.count_nonzero(np.isnan(values)))
        print("Masked count:", np.count_nonzero(np.ma.getmaskarray(masked)))
        print("Missing-value CSV parsing completed")


if __name__ == "__main__":
    main()
