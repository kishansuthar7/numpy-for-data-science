"""Exercise 06: Detect missing datetime64 values with NaT."""

import numpy as np


def main() -> None:
    dates = np.array(
        ["2026-12-01", "NaT", "2026-12-03", "2026-12-05", "NaT"],
        dtype="datetime64[D]",
    )
    missing_mask = np.isnat(dates)
    valid_dates = dates[~missing_mask]
    gaps = np.diff(valid_dates)

    print("EXERCISE 06: DATETIME MISSING VALUES")
    print("Dates:", dates)
    print("NaT mask:", missing_mask)
    print("Missing-date count:", np.count_nonzero(missing_mask))
    print("Valid dates:", valid_dates)
    print("Gaps between valid dates:", gaps)
    print("Datetime missing-value handling completed")


if __name__ == "__main__":
    main()
