"""Exercise 01: Save and restore arrays with NPY."""

import tempfile
from pathlib import Path

import numpy as np


def main() -> None:
    values = np.array([[10, 20], [30, 40]], dtype=np.int32)
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "values.npy"
        np.save(path, values, allow_pickle=False)
        restored = np.load(path, allow_pickle=False)

        print("EXERCISE 01: NPY ROUND TRIP")
        print("Restored array:\n", restored)
        print("Shape preserved:", restored.shape == values.shape)
        print("Dtype preserved:", restored.dtype == values.dtype)
        print("Values preserved:", np.array_equal(values, restored))
        print("NPY round-trip completed")


if __name__ == "__main__":
    main()
