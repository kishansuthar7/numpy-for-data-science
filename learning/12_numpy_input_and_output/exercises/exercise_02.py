"""Exercise 02: Write and read human-readable CSV data."""

import tempfile
from pathlib import Path

import numpy as np


def main() -> None:
    monthly_sales = np.array(
        [[120, 150, 180], [90, 110, 130]],
        dtype=np.int64,
    )
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "monthly_sales.csv"
        np.savetxt(
            path,
            monthly_sales,
            delimiter=",",
            fmt="%d",
            header="Jan,Feb,Mar",
            comments="",
        )
        restored = np.loadtxt(
            path,
            delimiter=",",
            skiprows=1,
            dtype=np.int64,
        )

        print("EXERCISE 02: CSV I/O")
        print("CSV contents:\n", path.read_text(encoding="utf-8"))
        print("Restored values:\n", restored)
        print("CSV round-trip exact:", np.array_equal(monthly_sales, restored))
        print("CSV input and output completed")


if __name__ == "__main__":
    main()
