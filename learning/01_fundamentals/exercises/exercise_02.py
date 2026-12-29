import numpy as np


def main() -> None:
    print("=" * 60)
    print("EXERCISE 02: NUMPY DATA TYPES")
    print("=" * 60)

    # --------------------------------
    # PART 1: TYPE PROMOTION
    # --------------------------------

    mixed_values = np.array([10, 20.5, 30])

    print("\nMIXED DATA TYPE ARRAY")
    print("Array:", mixed_values)
    print("Data type:", mixed_values.dtype)
    print("Element size:", mixed_values.itemsize)

    # --------------------------------
    # PART 2: EXPLICIT DATA TYPE
    # --------------------------------

    integer_array = np.array([10, 20, 30], dtype=np.int64)

    float_array = np.array([10, 20, 30], dtype=np.float64)

    print("\nEXPLICIT DATA TYPES")
    print("Integer array:", integer_array)
    print("Integer dtype:", integer_array.dtype)

    print("Float array:", float_array)
    print("Float dtype:", float_array.dtype)

    # --------------------------------
    # PART 3: TYPE CONVERSION
    # --------------------------------

    converted_array = mixed_values.astype(np.int64)

    print("\nTYPE CONVERSION")
    print("Original array:", mixed_values)
    print("Converted array:", converted_array)
    print("Converted dtype:", converted_array.dtype)

    # --------------------------------
    # PART 4: DATA TYPE COMPARISON
    # --------------------------------

    data_types = [np.int32, np.int64, np.float32, np.float64]

    print("\nDATA TYPE MEMORY COMPARISON")

    for data_type in data_types:
        array = np.array([10, 20, 30], dtype=data_type)

        print(
            f"{data_type.__name__:<10} "
            f"Itemsize: {array.itemsize} bytes | "
            f"Total: {array.nbytes} bytes"
        )

    print("\nEXPERIMENT COMPLETED!")


if __name__ == "__main__":
    main()
