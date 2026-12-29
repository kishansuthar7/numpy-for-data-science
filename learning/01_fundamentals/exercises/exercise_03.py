import numpy as np


def main() -> None:
    print("=" * 60)
    print("EXERCISE 03: NUMPY ARRAY PROPERTIES")
    print("=" * 60)

    # Five students, three subjects.
    marks = np.array(
        [
            [85, 90, 78],
            [76, 88, 92],
            [95, 91, 89],
            [67, 72, 80],
            [90, 85, 94],
        ],
        dtype=np.int64,
    )

    print("\nSTUDENT MARKS DATASET")
    print(marks)

    print("\nARRAY PROPERTIES")

    print("Number of dimensions:", marks.ndim)
    print("Array shape:", marks.shape)
    print("Total elements:", marks.size)
    print("Data type:", marks.dtype)
    print("Bytes per element:", marks.itemsize)
    print("Total memory:", marks.nbytes, "bytes")

    # Verify the memory calculation.
    expected_memory = marks.size * marks.itemsize

    assert marks.nbytes == expected_memory

    print("\nMEMORY VERIFICATION")
    print("Calculated memory:", expected_memory, "bytes")
    print("Memory verification successful!")

    # Dataset interpretation.
    rows, columns = marks.shape

    print("\nDATASET INTERPRETATION")
    print("Number of students:", rows)
    print("Number of subjects:", columns)

    print("\nEXPERIMENT COMPLETED!")


if __name__ == "__main__":
    main()
