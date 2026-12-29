"""
Module 03: NumPy Array Manipulation

Real-world scenario:
An e-commerce company wants to restructure sales data
for reporting and downstream machine learning workflows.
"""

import numpy as np


def section(title: str) -> None:
    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)


def main() -> None:
    # --------------------------------------------------
    # 1. RESHAPE
    # --------------------------------------------------
    section("1. RESHAPE")

    monthly_sales = np.arange(1, 13)

    print("Original 1D array:", monthly_sales)
    print("Original shape:", monthly_sales.shape)

    quarterly_sales = monthly_sales.reshape(4, 3)

    print("\nReshaped into 4 products x 3 months:")
    print(quarterly_sales)
    print("New shape:", quarterly_sales.shape)

    # --------------------------------------------------
    # 2. RESIZE
    # --------------------------------------------------
    section("2. RESIZE")

    original = np.array([10, 20, 30, 40])

    resized = np.resize(original, (3, 3))

    print("Original:", original)
    print("np.resize result:\n", resized)

    # ndarray.resize modifies the original array in-place.
    in_place = np.array([1, 2, 3, 4])
    in_place.resize((2, 3))

    print("\nndarray.resize result:\n", in_place)

    # --------------------------------------------------
    # 3. FLATTEN VS RAVEL
    # --------------------------------------------------
    section("3. FLATTEN VS RAVEL")

    matrix = np.array(
        [
            [10, 20, 30],
            [40, 50, 60],
        ]
    )

    flattened = matrix.flatten()
    raveled = matrix.ravel()

    print("Original matrix:\n", matrix)
    print("Flatten:", flattened)
    print("Ravel:", raveled)

    print("Flatten shares memory:", np.shares_memory(matrix, flattened))
    print("Ravel shares memory:", np.shares_memory(matrix, raveled))

    # --------------------------------------------------
    # 4. TRANSPOSE
    # --------------------------------------------------
    section("4. TRANSPOSE")

    product_sales = np.array(
        [
            [100, 120, 140],
            [80, 90, 110],
        ]
    )

    transposed = product_sales.T

    print("Original shape:", product_sales.shape)
    print("Original:\n", product_sales)

    print("\nTransposed shape:", transposed.shape)
    print("Transposed:\n", transposed)

    # --------------------------------------------------
    # 5. CONCATENATE
    # --------------------------------------------------
    section("5. CONCATENATE")

    january = np.array(
        [
            [100, 200],
            [150, 250],
        ]
    )

    february = np.array(
        [
            [120, 220],
            [170, 270],
        ]
    )

    rows_combined = np.concatenate(
        (january, february),
        axis=0,
    )

    columns_combined = np.concatenate(
        (january, february),
        axis=1,
    )

    print("Axis 0 concatenation:\n", rows_combined)
    print("\nAxis 1 concatenation:\n", columns_combined)

    # --------------------------------------------------
    # 6. STACKING
    # --------------------------------------------------
    section("6. STACKING")

    store_a = np.array([100, 150, 200])
    store_b = np.array([120, 170, 220])

    print("vstack:\n", np.vstack((store_a, store_b)))
    print("\nhstack:", np.hstack((store_a, store_b)))
    print("\nstack axis 0:\n", np.stack((store_a, store_b), axis=0))
    print("\nstack axis 1:\n", np.stack((store_a, store_b), axis=1))

    # --------------------------------------------------
    # 7. SPLITTING
    # --------------------------------------------------
    section("7. SPLITTING")

    data = np.arange(1, 13)

    equal_parts = np.split(data, 3)
    unequal_parts = np.array_split(data, 5)

    print("Original:", data)
    print("\nEqual split:")
    for part in equal_parts:
        print(part)

    print("\nUnequal split:")
    for part in unequal_parts:
        print(part)

    # --------------------------------------------------
    # 8. EXPAND DIMS AND SQUEEZE
    # --------------------------------------------------
    section("8. EXPAND_DIMS AND SQUEEZE")

    features = np.array([10, 20, 30, 40])

    column = np.expand_dims(features, axis=1)
    row = np.expand_dims(features, axis=0)

    print("Original shape:", features.shape)
    print("Column shape:", column.shape)
    print("Row shape:", row.shape)

    restored = np.squeeze(column)

    print("Squeezed shape:", restored.shape)
    print("Restored array:", restored)

    # --------------------------------------------------
    # 9. INTEGRATED DATA TRANSFORMATION
    # --------------------------------------------------
    section("9. INTEGRATED DATA TRANSFORMATION")

    # 3 products, 4 months, 2 stores.
    store_sales = np.array(
        [
            [
                [100, 120, 140, 160],
                [80, 90, 100, 110],
                [200, 210, 220, 230],
            ],
            [
                [110, 130, 150, 170],
                [85, 95, 105, 115],
                [205, 215, 225, 235],
            ],
        ]
    )

    print("Original shape:", store_sales.shape)

    # Combine the two stores along the store axis.
    combined_stores = np.concatenate(
        (store_sales[0:1], store_sales[1:2]),
        axis=0,
    )

    print("Combined shape:", combined_stores.shape)

    # Product totals across stores and months.
    product_totals = np.sum(combined_stores, axis=(0, 2))

    print("Total sales per product:", product_totals)

    # Convert product totals into a column vector.
    totals_column = np.expand_dims(product_totals, axis=1)

    print("Totals column shape:", totals_column.shape)
    print(totals_column)


if __name__ == "__main__":
    main()
