"""Exercise 04: Detect NaT and safely analyze completed records."""

import numpy as np


def main() -> None:
    promised = np.array(
        ["2026-12-04", "NaT", "2026-12-09", "NaT"],
        dtype="datetime64[D]",
    )
    actual = np.array(
        ["2026-12-05", "NaT", "2026-12-08", "2026-12-12"],
        dtype="datetime64[D]",
    )
    complete = ~np.isnat(promised) & ~np.isnat(actual)
    durations = (actual[complete] - promised[complete]) / np.timedelta64(1, "D")

    print("EXERCISE 04: NAT HANDLING")
    print("Promised dates:", promised)
    print("Actual dates:", actual)
    print("Complete-record mask:", complete)
    print("Missing actual dates:", np.isnat(actual))
    print("Actual minus promised (days):", durations)
    print("Mean deviation:", float(np.mean(durations)))
    print("NaT handling completed")


if __name__ == "__main__":
    main()
