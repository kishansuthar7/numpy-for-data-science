"""
Exercise 08: Multi-Store Sales Transformation

Scenario:
A company has sales from three stores,
four products and three months.

Array dimensions:
Store x Product x Month
"""

import numpy as np


def main():
    stores = np.array(["Store A", "Store B", "Store C"])
    products = np.array(["Laptop", "Mouse", "Keyboard", "Monitor"])
    months = np.array(["Jan", "Feb", "Mar"])

    sales = np.array(
        [
            [
                [100, 120, 140],
                [80, 90, 100],
                [150, 160, 170],
                [200, 210, 220],
            ],
            [
                [110, 130, 150],
                [85, 95, 105],
                [155, 165, 175],
                [205, 215, 225],
            ],
            [
                [120, 140, 160],
                [90, 100, 110],
                [160, 170, 180],
                [210, 220, 230],
            ],
        ]
    )

    print("=" * 65)
    print("MULTI-STORE SALES TRANSFORMATION")
    print("=" * 65)

    # 1. Dataset structure.
    print("\n1. DATASET INFORMATION")
    print("Shape:", sales.shape)
    print("Dimensions:", sales.ndim)
    print("Total values:", sales.size)

    # 2. Total sales per store.
    print("\n2. TOTAL SALES PER STORE")
    store_totals = np.sum(sales, axis=(1, 2))

    for store, total in zip(stores, store_totals, strict=True):
        print(f"{store}: {total}")

    # 3. Total sales per product across all stores and months.
    print("\n3. TOTAL SALES PER PRODUCT")
    product_totals = np.sum(sales, axis=(0, 2))

    for product, total in zip(products, product_totals, strict=True):
        print(f"{product}: {total}")

    # 4. Total sales per month across all stores and products.
    print("\n4. TOTAL SALES PER MONTH")
    monthly_totals = np.sum(sales, axis=(0, 1))

    for month, total in zip(months, monthly_totals, strict=True):
        print(f"{month}: {total}")

    # 5. Transpose to Product x Month x Store.
    print("\n5. TRANSPOSED DATA")
    transposed = np.transpose(sales, (1, 2, 0))
    print("New shape:", transposed.shape)

    # 6. Combine first two stores along store axis.
    print("\n6. FIRST TWO STORES")
    first_two_stores = np.concatenate(
        (sales[0:1], sales[1:2]),
        axis=0,
    )
    print("Shape:", first_two_stores.shape)

    # 7. Reshape into one row per store-product pair.
    print("\n7. RESHAPED DATA")
    reshaped = sales.reshape(12, 3)
    print("Shape:", reshaped.shape)
    print(reshaped)

    # 8. Split months into separate arrays.
    print("\n8. MONTHLY SPLIT")
    monthly_parts = np.split(sales, 3, axis=2)

    for month, part in zip(months, monthly_parts, strict=True):
        print(f"{month} shape:", part.shape)

    # 9. Expand product totals into a column.
    print("\n9. PRODUCT TOTALS COLUMN")
    totals_column = np.expand_dims(product_totals, axis=1)
    print(totals_column)
    print("Shape:", totals_column.shape)

    # 10. Independent backup.
    print("\n10. DATA BACKUP")
    backup = sales.copy()

    print("Shares memory:", np.shares_memory(sales, backup))
    print("Backup created:", backup.shape)


if __name__ == "__main__":
    main()
