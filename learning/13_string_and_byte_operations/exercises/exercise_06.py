"""Exercise 06: Encode and decode Unicode labels using UTF-8."""

import numpy as np


def main() -> None:
    labels = np.array(["café", "jalapeño", "東京"])
    encoded = np.strings.encode(labels, encoding="utf-8")
    decoded = np.strings.decode(encoded, encoding="utf-8")

    print("EXERCISE 06: UTF-8 ENCODING")
    print("Original Unicode (ASCII-safe):", [ascii(value) for value in labels])
    print("Encoded bytes:", encoded)
    print("Decoded Unicode (ASCII-safe):", [ascii(value) for value in decoded])
    print("Round-trip exact:", np.array_equal(labels, decoded))
    print("UTF-8 encoding completed")


if __name__ == "__main__":
    main()
