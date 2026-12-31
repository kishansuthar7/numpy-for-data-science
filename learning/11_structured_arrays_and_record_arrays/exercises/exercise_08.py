"""Exercise 08: Enrich and reduce a structured retail transaction array."""

import numpy as np
from numpy.lib import recfunctions as rfn


def main() -> None:
    dtype = np.dtype(
        [("transaction_id", "i8"), ("product", "U12"), ("units", "i4"), ("price", "f8")]
    )
    transactions = np.array(
        [
            (9001, "Laptop", 2, 65000.0),
            (9002, "Mouse", 5, 800.0),
            (9003, "Monitor", 1, 12000.0),
        ],
        dtype=dtype,
    )
    revenue = transactions["units"] * transactions["price"]
    enriched = rfn.append_fields(
        transactions,
        names="revenue",
        data=revenue,
        dtypes=np.float64,
        usemask=False,
    )
    compact = rfn.drop_fields(enriched, "price", usemask=False)

    print("EXERCISE 08: STRUCTURED RETAIL PIPELINE")
    print("Enriched fields:", enriched.dtype.names)
    print("Revenue values:", enriched["revenue"])
    print("Total revenue:", np.sum(enriched["revenue"]))
    print("Compact fields:", compact.dtype.names)
    print("Record count preserved:", compact.size == transactions.size)
    print("Structured retail pipeline completed")


if __name__ == "__main__":
    main()
