"""Exercise 02: Clean text using vectorized NumPy string functions."""

import numpy as np


def main() -> None:
    raw = np.array(["  wireless mouse ", "KEYBOARD  ", "  Gaming Monitor"])
    trimmed = np.strings.strip(raw)
    normalized = np.strings.upper(np.strings.replace(trimmed, " ", "_"))

    print("EXERCISE 02: VECTORISED TEXT CLEANING")
    print("Raw:", raw)
    print("Trimmed:", trimmed)
    print("Normalized:", normalized)
    print("Lowercase:", np.strings.lower(trimmed))
    print("Title case:", np.strings.title(trimmed))
    print("Vectorized text cleaning completed")


if __name__ == "__main__":
    main()
