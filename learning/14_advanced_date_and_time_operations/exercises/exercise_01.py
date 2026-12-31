"""Exercise 01: Create datetime64 arrays at different resolutions."""

import numpy as np


def main() -> None:
    days = np.array(
        ["2026-12-01", "2026-12-02", "2026-12-03"],
        dtype="datetime64[D]",
    )
    seconds = np.array(
        ["2026-12-01T09:15:00", "2026-12-01T10:45:30"],
        dtype="datetime64[s]",
    )

    print("EXERCISE 01: DATETIME64 RESOLUTIONS")
    print("Days:", days)
    print("Day dtype metadata:", np.datetime_data(days.dtype))
    print("Second-resolution values:", seconds)
    print("Second dtype metadata:", np.datetime_data(seconds.dtype))
    print("Formatted seconds:", np.datetime_as_string(seconds, unit="s"))
    print("Datetime64 creation completed")


if __name__ == "__main__":
    main()
