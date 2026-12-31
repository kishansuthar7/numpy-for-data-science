"""Exercise 06: Read an NPY array using memory mapping."""

import tempfile
from pathlib import Path

import numpy as np


def main() -> None:
    data = np.arange(60, dtype=np.float64).reshape(20, 3)

    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "large_data.npy"
        np.save(path, data, allow_pickle=False)
        mapped = np.load(path, mmap_mode="r", allow_pickle=False)

        print("EXERCISE 06: MEMORY MAPPING")
        print("Mapped object:", type(mapped).__name__)
        print("Shape:", mapped.shape)
        print("First five rows:\n", mapped[:5])
        print("Selected slice sum:", np.sum(mapped[5:10]))
        print("Is memmap:", isinstance(mapped, np.memmap))

        del mapped
        print("Memory mapping read completed")


if __name__ == "__main__":
    main()
