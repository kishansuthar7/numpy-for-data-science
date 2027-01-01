"""
Module 02 - Lesson 01
NumPy Indexing and Slicing Fundamentals

Scenario:
Analyze monthly product sales for a retail company.

Rows    -> Products
Columns -> Months
Values  -> Units sold
"""

import numpy as np


def classify_june_sales(
    june_sales: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """Classify sales strictly above 200 units as high performers."""
    high_performing_mask = june_sales > 200

    performance_labels = np.where(
        high_performing_mask,
        "High Performer",
        "Standard",
    )

    return high_performing_mask, performance_labels


def print_section(title: str) -> None:
    """Print a formatted section heading."""
    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)


def main() -> None:
    # ---------------------------------------------------------
    # 1. CREATE THE DATASET
    # ---------------------------------------------------------

    products = ["Laptop", "Mouse", "Keyboard", "Webcam", "Monitor"]

    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

    sales = np.array(
        [
            [120, 135, 128, 150, 160, 172],
            [80, 82, 90, 95, 110, 115],
            [200, 195, 210, 220, 230, 245],
            [45, 50, 48, 55, 60, 62],
            [300, 310, 305, 320, 330, 350],
        ],
        dtype=np.int64,
    )

    print_section("1. ORIGINAL SALES DATA")

    print("Products:", products)
    print("Months:", months)
    print("\nSales matrix:\n", sales)

    print("\nShape:", sales.shape)
    print("Dimensions:", sales.ndim)

    # ---------------------------------------------------------
    # 2. POSITIVE INDEXING
    # ---------------------------------------------------------

    print_section("2. POSITIVE INDEXING")

    laptop_january_sales = sales[0, 0]

    keyboard_march_sales = sales[2, 2]

    print("Laptop sales in January:", laptop_january_sales)
    print("Keyboard sales in March:", keyboard_march_sales)

    # ---------------------------------------------------------
    # 3. NEGATIVE INDEXING
    # ---------------------------------------------------------

    print_section("3. NEGATIVE INDEXING")

    last_product_last_month = sales[-1, -1]

    last_product_january = sales[-1, 0]

    print("Last product, last month:", last_product_last_month)
    print("Last product, January:", last_product_january)

    # ---------------------------------------------------------
    # 4. ROW SLICING
    # ---------------------------------------------------------

    print_section("4. ROW SLICING")

    first_two_products = sales[:2, :]

    middle_three_products = sales[1:4, :]

    print("First two products:\n", first_two_products)

    print("\nMiddle three products:\n", middle_three_products)

    # ---------------------------------------------------------
    # 5. COLUMN SLICING
    # ---------------------------------------------------------

    print_section("5. COLUMN SLICING")

    january_sales = sales[:, 0]

    first_three_months = sales[:, :3]

    print("January sales:", january_sales)

    print("\nFirst three months:\n", first_three_months)

    # ---------------------------------------------------------
    # 6. EXTRACT A SUBMATRIX
    # ---------------------------------------------------------

    print_section("6. SUBMATRIX EXTRACTION")

    selected_sales = sales[1:4, 1:4]

    print("Sales of Mouse, Keyboard and Webcam")
    print("From February to April:\n", selected_sales)

    # ---------------------------------------------------------
    # 7. FANCY INDEXING
    # ---------------------------------------------------------

    print_section("7. FANCY INDEXING")

    selected_products = sales[[0, 2, 4], :]

    selected_product_names = [products[index] for index in [0, 2, 4]]

    print("Selected products:", selected_product_names)
    print("Selected sales:\n", selected_products)

    # ---------------------------------------------------------
    # 8. BOOLEAN INDEXING
    # ---------------------------------------------------------

    print_section("8. BOOLEAN INDEXING")

    june_sales = sales[:, 5]

    high_performing_mask, performance_labels = classify_june_sales(june_sales)

    high_performing_products = sales[high_performing_mask]

    high_performing_names = [
        products[index] for index in np.where(high_performing_mask)[0]
    ]

    print("June sales:", june_sales)
    print("Boolean mask:", high_performing_mask)

    print("Products selling more than 200 units in June:")
    print(high_performing_names)

    print("Their sales records:\n", high_performing_products)

    # ---------------------------------------------------------
    # 9. NP.WHERE()
    # ---------------------------------------------------------

    print_section("9. NP.WHERE()")

    for product, label in zip(
        products,
        performance_labels,
        strict=True,
    ):
        print(f"{product}: {label}")

    # ---------------------------------------------------------
    # 10. VIEWS VS COPIES
    # ---------------------------------------------------------

    print_section("10. VIEWS VS COPIES")

    # Basic slicing normally creates a view.
    sales_view = sales[0:2, 1:3]

    original_value = sales[0, 1]

    print("Does view share memory with original?")
    print(np.shares_memory(sales, sales_view))

    print("\nOriginal value:", original_value)

    sales_view[0, 0] = 999

    print("After modifying view:", sales[0, 1])

    # Restore original dataset.
    sales[0, 1] = original_value

    # Explicit copy.
    sales_copy = sales[0:2, 1:3].copy()

    print("\nDoes copy share memory with original?")
    print(np.shares_memory(sales, sales_copy))

    sales_copy[0, 0] = 777

    print("Copy modified value:", sales_copy[0, 0])
    print("Original dataset value:", sales[0, 1])


if __name__ == "__main__":
    main()
