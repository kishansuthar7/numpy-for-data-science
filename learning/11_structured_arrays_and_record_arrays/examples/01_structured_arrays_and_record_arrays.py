"""Module 11: Structured Arrays and Record Arrays.

Scenario:
A retailer stores fixed-layout transactions. Each record has mixed field
types, while calculations operate on selected numeric fields.
"""

from __future__ import annotations

import numpy as np
from numpy.lib import recfunctions as rfn


def build_transactions() -> np.ndarray:
    """Create a structured array of retail transactions."""
    transaction_dtype = np.dtype(
        [
            ("transaction_id", np.int64),
            ("store", "U12"),
            ("product", "U16"),
            ("units", np.int32),
            ("unit_price", np.float64),
            ("discount_rate", np.float64),
        ]
    )
    rows = [
        (1001, "Jaipur", "Laptop", 2, 65000.0, 0.05),
        (1002, "Delhi", "Mouse", 5, 800.0, 0.00),
        (1003, "Mumbai", "Keyboard", 3, 2500.0, 0.10),
        (1004, "Jaipur", "Monitor", 1, 12000.0, 0.05),
        (1005, "Delhi", "Laptop", 1, 65000.0, 0.02),
        (1006, "Mumbai", "Mouse", 4, 800.0, 0.00),
    ]
    return np.array(rows, dtype=transaction_dtype)


def main() -> None:
    transactions = build_transactions()

    print("=" * 68)
    print("             RETAIL STRUCTURED RECORD SYSTEM")
    print("=" * 68)

    print("\n1. STRUCTURED DTYPE")
    print("Records:", transactions)
    print("Shape:", transactions.shape)
    print("Dtype:", transactions.dtype)
    print("Field names:", transactions.dtype.names)
    print("Record itemsize:", transactions.dtype.itemsize)

    print("\n2. FIELD ACCESS")
    print("Transaction IDs:", transactions["transaction_id"])
    print("Products:", transactions["product"])
    print("Unit prices:", transactions["unit_price"])
    print("Selected fields:\n", transactions[["transaction_id", "product"]])

    print("\n3. DERIVED FIELD: NET REVENUE")
    gross_revenue = transactions["units"] * transactions["unit_price"]
    discount_amount = gross_revenue * transactions["discount_rate"]
    net_revenue = gross_revenue - discount_amount
    enriched = rfn.append_fields(
        transactions,
        names="net_revenue",
        data=net_revenue,
        dtypes=np.float64,
        usemask=False,
    )
    print("Gross revenue:", gross_revenue)
    print("Net revenue:", enriched["net_revenue"])
    print("Enriched dtype names:", enriched.dtype.names)

    print("\n4. BOOLEAN FILTERING")
    high_value_mask = enriched["net_revenue"] >= 20000
    high_value = enriched[high_value_mask]
    print("High-value transaction IDs:", high_value["transaction_id"])
    print("High-value stores:", high_value["store"])
    print("High-value net revenue:", high_value["net_revenue"])

    print("\n5. SORTING BY STRUCTURED FIELDS")
    sorted_by_store_revenue = np.sort(
        enriched,
        order=["store", "net_revenue"],
        kind="stable",
    )
    print("Store then revenue ascending:")
    for record in sorted_by_store_revenue:
        print(
            f"{record['store']:8s} | {record['product']:9s} | "
            f"Rs. {record['net_revenue']:,.2f}"
        )

    descending_revenue_order = np.argsort(
        -enriched["net_revenue"],
        kind="stable",
    )
    print("Transaction IDs by net revenue descending:")
    print(enriched["transaction_id"][descending_revenue_order])

    print("\n6. RECORD ARRAY ATTRIBUTE ACCESS")
    record_view = enriched.view(np.recarray)
    print("Record-array type:", type(record_view).__name__)
    print("Store field via attribute:", record_view.store)
    print("Net revenue via attribute:", record_view.net_revenue)
    print("Explicit field syntax remains available:", record_view["product"])

    print("\n7. NESTED STRUCTURED DTYPE")
    nested_dtype = np.dtype(
        [
            ("transaction_id", np.int64),
            (
                "customer",
                [
                    ("customer_id", np.int64),
                    ("segment", "U12"),
                ],
            ),
            ("amount", np.float64),
        ]
    )
    nested_records = np.array(
        [
            (1001, (501, "Retail"), 123500.0),
            (1002, (502, "Business"), 4000.0),
            (1003, (503, "Retail"), 6750.0),
        ],
        dtype=nested_dtype,
    )
    print("Nested records:", nested_records)
    print("Customer IDs:", nested_records["customer"]["customer_id"])
    print("Customer segments:", nested_records["customer"]["segment"])

    print("\n8. MEMORY OFFSETS AND ALIGNED DTYPES")
    packed_dtype = np.dtype([("flag", "i1"), ("amount", "f8")])
    aligned_dtype = np.dtype([("flag", "i1"), ("amount", "f8")], align=True)
    print("Packed itemsize:", packed_dtype.itemsize)
    packed_offsets = {name: info[1] for name, info in packed_dtype.fields.items()}
    print("Packed offsets:", packed_offsets)
    print("Aligned itemsize:", aligned_dtype.itemsize)
    aligned_offsets = {name: info[1] for name, info in aligned_dtype.fields.items()}
    print("Aligned offsets:", aligned_offsets)

    print("\n9. DROPPING A FIELD")
    compact = rfn.drop_fields(enriched, "discount_rate", usemask=False)
    print("Fields after dropping discount_rate:", compact.dtype.names)
    print("Record count preserved:", compact.size == enriched.size)

    print("\n" + "=" * 68)
    print("STRUCTURED ARRAY ANALYSIS COMPLETED")
    print("=" * 68)


if __name__ == "__main__":
    main()
