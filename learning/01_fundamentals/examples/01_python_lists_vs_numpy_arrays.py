from __future__ import annotations

import statistics
import sys
import timeit

import numpy as np


def format_bytes(num_bytes: int) -> str:
    """Format a byte count using readable binary units."""
    size = float(num_bytes)
    units = ("B", "KiB", "MiB", "GiB", "TiB", "PiB", "EiB")
    unit_index = 0

    while size >= 1024 and unit_index < len(units) - 1:
        size /= 1024
        unit_index += 1

    return f"{size:,.2f} {units[unit_index]}"


def show_basic_behavior() -> None:
    """Compare how lists and NumPy arrays interpret common operators."""
    print("\n1. BASIC BEHAVIOUR")

    left_list = [10, 20, 30]
    right_list = [1, 2, 3]

    print(f"Python list +: {left_list + right_list}")
    print(f"Python list * 2: {left_list * 2}")

    left_array = np.array(left_list, dtype=np.int64)
    right_array = np.array(right_list, dtype=np.int64)

    print(f"NumPy array +: {left_array + right_array}")
    print(f"NumPy array * 2: {left_array * 2}")

    mixed_list = [10, 20.5, 30]
    mixed_array = np.array(mixed_list)

    print(f"Mixed Python list: {mixed_list}")
    print(f"Mixed NumPy array: {mixed_array}")
    print(f"NumPy mixed-array dtype: {mixed_array.dtype}")


def show_data_science_example() -> None:
    """Calculate product revenue from two numerical features."""
    print("\n2. SMALL DATA-SCIENCE EXAMPLE: PRODUCT REVENUE")

    product_names = ["Notebook", "Backpack", "Pen Pack", "Calculator"]
    units_sold = [10, 5, 12, 4]
    price_per_unit = [50.0, 450.0, 30.0, 250.0]

    # Python list implementation.
    list_revenue = [
        units * price for units, price in zip(units_sold, price_per_unit, strict=True)
    ]

    # NumPy implementation.
    units_array = np.array(units_sold, dtype=np.int64)
    price_array = np.array(price_per_unit, dtype=np.float64)

    numpy_revenue = units_array * price_array

    print("Product       Units   Unit price   Revenue (Python)   Revenue (NumPy)")
    print("-" * 72)

    for name, units, price, list_value, numpy_value in zip(
        product_names,
        units_sold,
        price_per_unit,
        list_revenue,
        numpy_revenue,
        strict=True,
    ):
        print(
            f"{name:<13} {units:>5} {price:>12.2f}"
            f" {list_value:>17.2f} {numpy_value:>17.2f}"
        )

    print(f"\nNumPy units dtype: {units_array.dtype}")
    print(f"NumPy price dtype: {price_array.dtype}")
    print(f"Revenue array shape: {numpy_revenue.shape}")
    print(f"Total revenue: {numpy_revenue.sum():.2f}")


def show_array_properties() -> None:
    """Inspect the basic properties of a two-dimensional feature matrix."""
    print("\n3. NUMPY ARRAY PROPERTIES")

    # Each row represents one product.
    # Columns represent units sold and price per unit.
    feature_matrix = np.array(
        [
            [10, 50.0],
            [5, 450.0],
            [12, 30.0],
            [4, 250.0],
        ],
        dtype=np.float64,
    )

    print("Feature matrix:")
    print(feature_matrix)

    print(f"Number of dimensions (ndim): {feature_matrix.ndim}")
    print(f"Shape (rows, columns): {feature_matrix.shape}")
    print(f"Total elements (size): {feature_matrix.size}")
    print(f"Data type (dtype): {feature_matrix.dtype}")
    print(f"Bytes per element (itemsize): {feature_matrix.itemsize}")
    print(f"Element-buffer size (nbytes): {format_bytes(feature_matrix.nbytes)}")
    print(f"C-contiguous: {feature_matrix.flags.c_contiguous}")


def show_memory_comparison() -> None:
    """Estimate storage for a Python list and an owning NumPy array."""
    print("\n4. APPROXIMATE MEMORY COMPARISON")

    number_of_values = 300_000

    values_list = list(range(number_of_values))
    values_array = np.arange(number_of_values, dtype=np.int64)

    # Python list: list container + referenced integer objects.
    list_container_bytes = sys.getsizeof(values_list)
    list_element_bytes = sum(sys.getsizeof(value) for value in values_list)
    list_total_bytes = list_container_bytes + list_element_bytes

    # For this owning array, sys.getsizeof includes its data buffer.
    numpy_total_bytes = sys.getsizeof(values_array)
    numpy_data_bytes = values_array.nbytes

    print(f"Number of values: {number_of_values:,}")
    print(f"Python list container: {format_bytes(list_container_bytes)}")
    print(f"Python list elements: {format_bytes(list_element_bytes)}")
    print(f"Python list approx total: {format_bytes(list_total_bytes)}")
    print(f"NumPy array data buffer: {format_bytes(numpy_data_bytes)}")
    print(f"NumPy array approx object + data: {format_bytes(numpy_total_bytes)}")

    if numpy_total_bytes > 0:
        memory_ratio = list_total_bytes / numpy_total_bytes
        print(f"Approx. list-to-array memory ratio: {memory_ratio:.2f}x")

    print(
        "Note: These are Python-runtime measurements, not universal "
        "constants. Views, shared objects, Python builds, and dtypes "
        "can change the result."
    )


def show_performance_comparison() -> None:
    """Benchmark equivalent element-wise multiplication workloads."""
    print("\n5. PERFORMANCE COMPARISON")

    number_of_values = 300_000

    values_list = list(range(number_of_values))
    values_array = np.arange(number_of_values, dtype=np.int64)

    repetitions = 5
    operations_per_repeat = 3

    python_times = timeit.repeat(
        lambda: [value * 2 for value in values_list],
        repeat=repetitions,
        number=operations_per_repeat,
    )

    numpy_times = timeit.repeat(
        lambda: values_array * 2,
        repeat=repetitions,
        number=operations_per_repeat,
    )

    python_ms = statistics.median(python_times) / operations_per_repeat * 1_000

    numpy_ms = statistics.median(numpy_times) / operations_per_repeat * 1_000

    print(f"Values processed per operation: {number_of_values:,}")
    print(f"Python list median time: {python_ms:.3f} ms")
    print(f"NumPy array median time: {numpy_ms:.3f} ms")

    if numpy_ms > 0:
        print(f"Observed speed ratio: {python_ms / numpy_ms:.2f}x")

    print(
        "Note: Timing depends on CPU, background processes, "
        "Python/NumPy builds, array size, and the operation. "
        "Run more than once before drawing conclusions."
    )


def main() -> None:
    """Run all demonstrations in a predictable order."""
    print("=" * 72)
    print("PYTHON LISTS VS NUMPY ARRAYS")
    print(f"NumPy version: {np.__version__}")
    print("=" * 72)

    show_basic_behavior()
    show_data_science_example()
    show_array_properties()
    show_memory_comparison()
    show_performance_comparison()

    print("\nExperiment completed successfully.")


if __name__ == "__main__":
    main()
