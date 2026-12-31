"""Exercise 07: Create and write a memory-mapped NPY array in batches."""

import tempfile
from pathlib import Path

import numpy as np


def main() -> None:
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "batch_output.npy"
        mapped = np.lib.format.open_memmap(
            path,
            mode="w+",
            dtype=np.int32,
            shape=(8, 4),
        )
        mapped[:4] = np.arange(16, dtype=np.int32).reshape(4, 4)
        mapped[4:] = np.arange(16, 32, dtype=np.int32).reshape(4, 4)
        mapped.flush()
        del mapped

        restored = np.load(path, mmap_mode="r", allow_pickle=False)
        print("EXERCISE 07: OPEN_MEMMAP")
        print("Restored shape:", restored.shape)
        print("First column:", restored[:, 0])
        print("Last row:", restored[-1])
        print("Batch writing completed")
        del restored


if __name__ == "__main__":
    main()
