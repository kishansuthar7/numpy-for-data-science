"""Exercise 05: Convert and format timestamps at multiple resolutions."""

import numpy as np


def main() -> None:
    timestamps = np.array(
        ["2026-12-01T09:30:15.250", "2026-12-01T11:45:40.500"],
        dtype="datetime64[ms]",
    )
    elapsed = timestamps[1] - timestamps[0]

    print("EXERCISE 05: TIME RESOLUTION")
    print("Timestamps:", np.datetime_as_string(timestamps, unit="ms"))
    print("Resolution metadata:", np.datetime_data(timestamps.dtype))
    print("Elapsed milliseconds:", elapsed / np.timedelta64(1, "ms"))
    print("Elapsed seconds:", elapsed / np.timedelta64(1, "s"))
    print("Timestamp resolution completed")


if __name__ == "__main__":
    main()
