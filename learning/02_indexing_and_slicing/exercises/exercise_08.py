"""
Exercise 08: Mini Project - Retail Sales Intelligence

Concepts:
- Indexing
- Slicing
- Fancy indexing
- Boolean indexing
- np.where()
- np.argmax()
- np.argmin()
- np.mean()
- np.sum()
"""

import numpy as np


def main():
    products = np.array(
        [
            "Laptop",
            "Mouse",
            "Keyboard",
            "Webcam",
            "Monitor",
            "Printer",
        ]
    )

    months = np.array(["Jan", "Feb", "Mar", "Apr", "May", "Jun"])

    sales = np.array(
        [
            [120, 135, 128, 150, 160, 172],
            [80, 82, 90, 95, 110, 115],
            [200, 195, 210, 220, 230, 245],
            [45, 50, 48, 55, 60, 62],
            [300, 310, 305, 320, 330, 350],
            [60, 65, 70, 72, 80, 90],
        ]
    )

    print("=" * 70)
    print("RETAIL SALES INTELLIGENCE DASHBOARD")
    print("=" * 70)

    # 1. Dataset information
    print("\n1. DATASET INFORMATION")

    print("Products:", len(products))
    print("Months:", len(months))
    print("Shape:", sales.shape)
    print("Dimensions:", sales.ndim)
    print("Total observations:", sales.size)

    # 2. Product-wise total sales
    print("\n2. PRODUCT-WISE TOTAL SALES")

    product_totals = np.sum(sales, axis=1)

    for product, total in zip(products, product_totals, strict=True):
        print(f"{product}: {total}")

    # 3. Month-wise total sales
    print("\n3. MONTH-WISE TOTAL SALES")

    monthly_totals = np.sum(sales, axis=0)

    for month, total in zip(months, monthly_totals, strict=True):
        print(f"{month}: {total}")

    # 4. Best performing product
    print("\n4. BEST PERFORMING PRODUCT")

    best_product_index = np.argmax(product_totals)

    print("Product:", products[best_product_index])
    print("Total sales:", product_totals[best_product_index])

    # 5. Lowest performing product
    print("\n5. LOWEST PERFORMING PRODUCT")

    lowest_product_index = np.argmin(product_totals)

    print("Product:", products[lowest_product_index])
    print("Total sales:", product_totals[lowest_product_index])

    # 6. June high performers
    print("\n6. JUNE HIGH PERFORMERS")

    june_sales = sales[:, -1]

    high_mask = june_sales > 150

    print(products[high_mask])
    print(june_sales[high_mask])

    # 7. Low-performing products
    print("\n7. LOW PERFORMERS")

    low_mask = product_totals < 500

    print(products[low_mask])
    print(product_totals[low_mask])

    # 8. Monthly average
    print("\n8. MONTHLY AVERAGE SALES")

    monthly_average = np.mean(sales, axis=0)

    for month, average in zip(months, monthly_average, strict=True):
        print(f"{month}: {average:.2f}")

    # 9. Performance classification
    print("\n9. PRODUCT CLASSIFICATION")

    classification = np.where(
        product_totals >= 1000,
        "High Performer",
        "Standard Performer",
    )

    for product, label in zip(
        products,
        classification,
        strict=True,
    ):
        print(f"{product}: {label}")

    # 10. Extract selected products and months
    print("\n10. SELECTED DATA")

    selected_data = sales[[0, 2, 4], [0, 2, 5]]

    print("Laptop Jan, Keyboard Mar, Monitor Jun:")
    print(selected_data)

    # 11. First and last three months
    print("\n11. FIRST AND LAST THREE MONTHS")

    first_three = sales[:, :3]
    last_three = sales[:, -3:]

    print("First three months:\n", first_three)
    print("Last three months:\n", last_three)

    # 12. Dataset copy
    print("\n12. DATASET COPY")

    sales_backup = sales.copy()

    print("Shares memory:", np.shares_memory(sales, sales_backup))

    print("Backup created successfully.")


if __name__ == "__main__":
    main()
