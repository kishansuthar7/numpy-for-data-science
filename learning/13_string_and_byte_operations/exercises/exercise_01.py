"""Exercise 01: Fixed-width Unicode and byte-string dtypes."""

import numpy as np


def main() -> None:
    names = np.array(["Mouse", "Keyboard", "Monitor"])
    short_names = np.array(["Mouse", "Keyboard"], dtype="U5")
    codes = np.array([b"LAP", b"MOU", b"KEY"], dtype="S3")

    print("EXERCISE 01: FIXED-WIDTH STRINGS")
    print("Unicode dtype:", names.dtype)
    print("Unicode item lengths:", np.strings.str_len(names))
    print("Truncated values:", short_names)
    print("Truncation detected:", short_names[1] != "Keyboard")
    print("Byte values:", codes)
    print("Byte dtype:", codes.dtype)
    print("Fixed-width string concepts completed")


if __name__ == "__main__":
    main()
