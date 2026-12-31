"""Exercise 04: Store multiple named arrays in an NPZ archive."""

import tempfile
from pathlib import Path

import numpy as np


def main() -> None:
    product_ids = np.array([101, 102, 103], dtype=np.int64)
    quantities = np.array([12, 20, 8], dtype=np.int32)
    prices = np.array([50.0, 75.0, 120.0])

    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "inventory.npz"
        np.savez(
            path,
            product_ids=product_ids,
            quantities=quantities,
            prices=prices,
            allow_pickle=False,
        )
        with np.load(path, allow_pickle=False) as archive:
            print("EXERCISE 04: NPZ ARCHIVE")
            print("Archive keys:", archive.files)
            print("Product IDs:", archive["product_ids"])
            print("Quantities:", archive["quantities"])
            print("Prices:", archive["prices"])
            print(
                "Arrays restored:",
                np.array_equal(archive["quantities"], quantities),
            )
        print("NPZ archive completed")


if __name__ == "__main__":
    main()
