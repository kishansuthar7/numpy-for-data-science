"""Module 13: String and Byte Operations.

Scenario:
A retail analytics team receives inconsistent product names, store labels,
and SKU codes. NumPy string ufuncs normalize and validate these fields.
"""

from __future__ import annotations

import numpy as np
from numpy.dtypes import StringDType


def main() -> None:
    print("=" * 68)
    print("          RETAIL TEXT CLEANING AND VALIDATION PIPELINE")
    print("=" * 68)

    print("\n1. FIXED-WIDTH UNICODE AND BYTE STRINGS")
    product_names = np.array(["Mouse", "Keyboard", "Monitor"])
    byte_codes = np.array([b"LAP", b"MOU", b"KEY"])
    narrow = np.array(["Mouse", "Keyboard"], dtype="U5")
    print("Unicode array:", product_names, "| dtype:", product_names.dtype)
    print("Byte array:", byte_codes, "| dtype:", byte_codes.dtype)
    print("Narrow fixed-width values:", narrow)
    print("Keyboard truncated:", narrow[1] != "Keyboard")

    print("\n2. VECTORISED CLEANING")
    raw_names = np.array(
        ["  wireless MOUSE  ", "KEYBOARD  ", "  gaming monitor"],
        dtype="U24",
    )
    cleaned_names = np.strings.title(np.strings.strip(raw_names))
    normalized_names = np.strings.upper(np.strings.replace(cleaned_names, " ", "_"))
    print("Raw names:", raw_names)
    print("Trimmed and title-cased:", cleaned_names)
    print("Normalized keys:", normalized_names)
    print("Lowercase:", np.strings.lower(cleaned_names))

    print("\n3. STRING VALIDATION AND SEARCH")
    sku_codes = np.array(["SKU-1001", "SKU-2045", "BAD-22", "SKU-3007"])
    valid_prefix = np.strings.startswith(sku_codes, "SKU-")
    valid_suffix = np.strings.endswith(sku_codes, ["1001", "2045", "22", "3007"])
    sku_lengths = np.strings.str_len(sku_codes)
    sku_positions = np.strings.find(sku_codes, "-")
    print("SKU codes:", sku_codes)
    print("Valid prefix:", valid_prefix)
    print("Valid suffix:", valid_suffix)
    print("Code lengths:", sku_lengths)
    print("Hyphen positions:", sku_positions)
    print("Accepted SKUs:", sku_codes[valid_prefix & valid_suffix])

    print("\n4. PARTITION AND RE-PARTITION")
    compound_codes = np.array(["STORE-JAI-1001", "STORE-DEL-1002", "STORE-MUM-1003"])
    first_parts = np.strings.partition(compound_codes, "-")
    last_parts = np.strings.rpartition(compound_codes, "-")
    print("Compound codes:", compound_codes)
    print("Partition before first hyphen:", first_parts[0])
    print("Partition separator:", first_parts[1])
    print("Partition after first hyphen:", first_parts[2])
    print("Final component:", last_parts[2])

    print("\n5. VARIABLE-WIDTH STRINGS WITH STRINGDTYPE")
    descriptions = np.array(
        [
            "Mouse",
            "Professional mechanical keyboard",
            "4K monitor with adjustable stand",
        ],
        dtype=StringDType(),
    )
    long_labels = np.strings.upper(descriptions)
    print("Descriptions:", descriptions)
    print("StringDType:", descriptions.dtype)
    print("Variable-width uppercase labels:", long_labels)
    print("Element lengths:", np.strings.str_len(descriptions))

    print("\n6. STRINGDTYPE MISSING SENTINEL")
    missing_sentinel = "<MISSING>"
    optional_labels = np.array(
        ["Laptop", missing_sentinel, "Gaming Mouse"],
        dtype=StringDType(na_object=missing_sentinel),
    )
    missing_mask = optional_labels == missing_sentinel
    normalized_optional = np.strings.upper(optional_labels)
    print("Labels:", optional_labels)
    print("Missing mask:", missing_mask)
    print("Uppercase with missing sentinel preserved:", normalized_optional)

    print("\n7. UTF-8 ENCODING AND DECODING")
    unicode_labels = np.array(["café", "jalapeño", "東京"])
    encoded = np.strings.encode(unicode_labels, encoding="utf-8")
    decoded = np.strings.decode(encoded, encoding="utf-8")
    print("Unicode labels (ASCII-safe):", [ascii(value) for value in unicode_labels])
    print("UTF-8 byte strings:", encoded)
    print("Decoded labels (ASCII-safe):", [ascii(value) for value in decoded])
    print("Unicode round-trip exact:", np.array_equal(unicode_labels, decoded))

    print("\n8. COMPARISON AND VECTORISED LABELING")
    categories = np.array(["LAPTOP", "MOUSE", "KEYBOARD", "MONITOR"])
    is_accessory = np.isin(categories, ["MOUSE", "KEYBOARD"])
    labels = np.where(is_accessory, "ACCESSORY", "COMPUTER")
    equality = np.strings.equal(categories, "MOUSE")
    print("Categories:", categories)
    print("Accessory mask:", is_accessory)
    print("Category labels:", labels)
    print("Exactly MOUSE:", equality)
    print("Category keyword count in labels:", np.strings.count(labels, "O"))

    print("\n9. RETAIL NORMALIZATION RESULT")
    store_labels = np.array([" jaipur ", "DELHI", " Mumbai  "])
    canonical_stores = np.strings.title(
        np.strings.strip(np.strings.lower(store_labels))
    )
    product_tokens = np.array([" lap-001 ", " mou-002 ", " key-003 "])
    canonical_tokens = np.strings.replace(
        np.strings.upper(np.strings.strip(product_tokens)),
        "-",
        "_",
    )
    print("Canonical stores:", canonical_stores)
    print("Canonical product tokens:", canonical_tokens)
    print(
        "All canonical tokens have expected prefix:",
        np.all(np.strings.startswith(canonical_tokens, ["LAP_", "MOU_", "KEY_"])),
    )

    print("\n" + "=" * 68)
    print("STRING AND BYTE OPERATIONS COMPLETED")
    print("=" * 68)


if __name__ == "__main__":
    main()
