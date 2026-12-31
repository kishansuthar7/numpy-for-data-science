"""Exercise 05: Compare compressed and uncompressed NPZ storage."""

import tempfile
from pathlib import Path

import numpy as np


def main() -> None:
    values = np.tile(np.arange(1000, dtype=np.int32), 100)

    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        plain_path = root / "plain.npz"
        compressed_path = root / "compressed.npz"

        np.savez(plain_path, values=values, allow_pickle=False)
        np.savez_compressed(compressed_path, values=values, allow_pickle=False)

        plain_size = plain_path.stat().st_size
        compressed_size = compressed_path.stat().st_size

        with np.load(compressed_path, allow_pickle=False) as archive:
            restored = archive["values"]

        print("EXERCISE 05: NPZ COMPRESSION")
        print("Uncompressed bytes:", plain_size)
        print("Compressed bytes:", compressed_size)
        print("Compressed archive smaller:", compressed_size < plain_size)
        print("Values preserved:", np.array_equal(values, restored))
        print("NPZ compression completed")


if __name__ == "__main__":
    main()
