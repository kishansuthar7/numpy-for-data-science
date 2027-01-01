"""Module 09: Sorting, Searching, Filtering and Set Operations.

Scenario:
A retail analytics system explores transaction-level data. Every position
in the parallel arrays refers to the same transaction.
"""

from __future__ import annotations

import numpy as np


def main() -> None:
    transaction_ids = np.array(
        [1007, 1002, 1011, 1004, 1009, 1001, 1014, 1006, 1013, 1003, 1010, 1005]
    )
    stores = np.array(
        [
            "JAI",
            "DEL",
            "MUM",
            "JAI",
            "DEL",
            "MUM",
            "JAI",
            "DEL",
            "MUM",
            "JAI",
            "DEL",
            "MUM",
        ]
    )
    products = np.array(
        [
            "LAP",
            "MOU",
            "KEY",
            "LAP",
            "MON",
            "MOU",
            "KEY",
            "LAP",
            "MON",
            "KEY",
            "MOU",
            "LAP",
        ]
    )
    units = np.array([1, 4, 2, 1, 1, 3, 5, 1, 2, 3, 6, 1], dtype=np.int64)
    unit_prices = np.array(
        [65000, 800, 2500, 65000, 12000, 800, 2500, 65000, 12000, 2500, 800, 65000],
        dtype=np.float64,
    )
    revenue = units * unit_prices

    print("=" * 68)
    print("      RETAIL TRANSACTION SORTING AND DISCOVERY")
    print("=" * 68)
    print("Transactions:", transaction_ids.size)
    print("Revenue values:", revenue)

    print("\n1. SORTING AND AXIS BEHAVIOUR")
    print("Sorted revenue:", np.sort(revenue, kind="stable"))
    revenue_grid = np.array(
        [[1200, 700, 900], [450, 1100, 800], [1000, 600, 1300]],
        dtype=np.int64,
    )
    print("Original grid:\n", revenue_grid)
    print("Sort each column (axis=0):\n", np.sort(revenue_grid, axis=0))
    print("Sort each row (axis=1):\n", np.sort(revenue_grid, axis=1))

    print("\n2. BOOLEAN FILTERING, WHERE AND NONZERO")
    high_value_mask = revenue >= 20000
    print("High-value transaction IDs:", transaction_ids[high_value_mask])
    print("High-value revenue:", revenue[high_value_mask])
    print("Revenue labels:", np.where(revenue >= 20000, "HIGH", "STANDARD"))
    print("High-value positions:", np.nonzero(high_value_mask)[0])

    print("\n3. RANKING WITH ARGSORT")
    descending_order = np.argsort(-revenue, kind="stable")
    print("Transaction IDs by descending revenue:", transaction_ids[descending_order])
    print("Revenue in descending order:", revenue[descending_order])
    print("Store labels remain aligned:", stores[descending_order])

    print("\n4. TOP-K WITH ARGPARTITION")
    top_k = 3
    selected = np.argpartition(revenue, -top_k)[-top_k:]
    selected = selected[np.argsort(-revenue[selected], kind="stable")]
    for position in selected:
        print(
            f"Transaction {transaction_ids[position]} | "
            f"Store {stores[position]} | "
            f"Product {products[position]} | "
            f"Revenue Rs. {revenue[position]:,.2f}"
        )

    print("\n5. SEARCHING SORTED REVENUE")
    sorted_revenue = np.sort(revenue)
    thresholds = np.array([5000, 20000, 65000], dtype=np.float64)
    left_positions = np.searchsorted(sorted_revenue, thresholds, side="left")
    right_positions = np.searchsorted(sorted_revenue, thresholds, side="right")
    print("Sorted revenue:", sorted_revenue)
    print("Thresholds:", thresholds)
    print("Left insertion positions:", left_positions)
    print("Right insertion positions:", right_positions)

    print("\n6. MULTI-KEY SORTING WITH LEXSORT")
    # Primary to secondary: store ascending, revenue descending,
    # then transaction ID ascending.
    multi_key_order = np.lexsort((transaction_ids, -revenue, stores))
    print("Store, revenue-descending, transaction-ID order:")
    for position in multi_key_order:
        print(
            f"{stores[position]} | Rs. {revenue[position]:,.2f} | "
            f"Transaction {transaction_ids[position]}"
        )

    print("\n7. UNIQUE VALUES AND FREQUENCY COUNTS")
    unique_products, product_counts = np.unique(products, return_counts=True)
    unique_stores, store_counts = np.unique(stores, return_counts=True)
    print("Product codes:", unique_products)
    print("Product transaction counts:", product_counts)
    print("Store codes:", unique_stores)
    print("Store transaction counts:", store_counts)

    print("\n8. PRODUCT CATALOG SET OPERATIONS")
    jaipur_catalog = np.array(["LAP", "MOU", "KEY", "MON", "TAB"])
    delhi_catalog = np.array(["LAP", "MOU", "MON", "CAM"])
    print("Jaipur catalog:", jaipur_catalog)
    print("Delhi catalog:", delhi_catalog)
    print("Common products:", np.intersect1d(jaipur_catalog, delhi_catalog))
    print("Combined catalog:", np.union1d(jaipur_catalog, delhi_catalog))
    print("Only Jaipur:", np.setdiff1d(jaipur_catalog, delhi_catalog))
    print("Catalog differences:", np.setxor1d(jaipur_catalog, delhi_catalog))
    print("Delhi catalog membership:", np.isin(jaipur_catalog, delhi_catalog))

    print("\n" + "=" * 68)
    print("SORTING AND DATA DISCOVERY COMPLETED")
    print("=" * 68)


if __name__ == "__main__":
    main()
