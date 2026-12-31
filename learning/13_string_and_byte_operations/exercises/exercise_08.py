"""Exercise 08: Integrated retail product-label cleaning pipeline."""

import numpy as np


def main() -> None:
    raw_store_names = np.array([" jaipur ", "DELHI", " Mumbai "])
    raw_skus = np.array([" lap-001 ", " mou-002 ", " BAD-X03 "])
    raw_categories = np.array([" laptops ", "ACCESSORIES", " monitors "])

    stores = np.strings.title(np.strings.strip(np.strings.lower(raw_store_names)))
    skus = np.strings.upper(np.strings.replace(np.strings.strip(raw_skus), "-", "_"))
    categories = np.strings.upper(np.strings.strip(raw_categories))
    valid_sku_mask = np.strings.startswith(skus, ["LAP_", "MOU_", "KEY_"])
    valid_format_mask = np.strings.isalnum(np.strings.replace(skus, "_", ""))

    print("EXERCISE 08: RETAIL TEXT-CLEANING PIPELINE")
    print("Canonical stores:", stores)
    print("Canonical SKUs:", skus)
    print("Canonical categories:", categories)
    print("Prefix validation:", valid_sku_mask)
    print("Alphanumeric SKU body:", valid_format_mask)
    print("Accepted SKUs:", skus[valid_sku_mask & valid_format_mask])
    print("Retail text-cleaning pipeline completed")


if __name__ == "__main__":
    main()
