"""Exercise 07: Inspect dtype offsets, itemsize, and alignment."""

import numpy as np


def describe_dtype(label: str, dtype: np.dtype) -> None:
    """Print the byte offset of every field."""
    offsets = {name: info[1] for name, info in dtype.fields.items()}
    print(f"{label} itemsize:", dtype.itemsize)
    print(f"{label} offsets:", offsets)


def main() -> None:
    fields = [("status", "i1"), ("amount", "f8"), ("count", "i4")]
    packed_dtype = np.dtype(fields)
    aligned_dtype = np.dtype(fields, align=True)

    print("EXERCISE 07: MEMORY LAYOUT")
    describe_dtype("Packed", packed_dtype)
    describe_dtype("Aligned", aligned_dtype)
    print("Aligned dtype flag:", aligned_dtype.isalignedstruct)
    print("Memory-layout inspection completed")


if __name__ == "__main__":
    main()
