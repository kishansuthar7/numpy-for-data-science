import numpy as np


def main() -> None:
    print("=" * 60)
    print("EXERCISE 04: NUMPY MEMORY ANALYSIS")
    print("=" * 60)

    number_of_elements = 1000

    data_types = {
        "int32": np.int32,
        "int64": np.int64,
        "float32": np.float32,
        "float64": np.float64,
    }

    print(f"\nNumber of elements: {number_of_elements:,}")

    print("\nMEMORY COMPARISON")
    print("-" * 60)

    for name, data_type in data_types.items():
        array = np.arange(number_of_elements, dtype=data_type)

        print(
            f"{name:<10} | "
            f"Itemsize: {array.itemsize:>2} bytes | "
            f"Total: {array.nbytes:>6} bytes"
        )

    print("-" * 60)

    print("\nTHEORETICAL MEMORY CALCULATION")

    for name, data_type in data_types.items():
        temporary_array = np.array([1], dtype=data_type)

        expected_memory = number_of_elements * temporary_array.itemsize

        print(
            f"{name:<10}: "
            f"{number_of_elements} x "
            f"{temporary_array.itemsize} = "
            f"{expected_memory} bytes"
        )

    print("\nEXPERIMENT COMPLETED!")


if __name__ == "__main__":
    main()
