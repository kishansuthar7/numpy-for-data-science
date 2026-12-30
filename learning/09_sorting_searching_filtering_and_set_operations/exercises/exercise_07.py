"""Exercise 07: Unique values, category counts, and inverse indexes."""

import numpy as np


def main() -> None:
    product_codes = np.array(
        ["LAP", "MOU", "KEY", "LAP", "MON", "MOU", "KEY", "LAP", "MON"]
    )
    unique_codes, first_positions, inverse, counts = np.unique(
        product_codes,
        return_index=True,
        return_inverse=True,
        return_counts=True,
    )

    print("EXERCISE 07: UNIQUE AND FREQUENCY COUNTS")
    print("Unique product codes:", unique_codes)
    print("First occurrence indexes:", first_positions)
    print("Frequency counts:", counts)
    print("Inverse indexes:", inverse)
    print("Reconstructed original:", unique_codes[inverse])
    print(
        "Reconstruction matches:",
        np.array_equal(unique_codes[inverse], product_codes),
    )
    print("Frequency analysis completed")


if __name__ == "__main__":
    main()
