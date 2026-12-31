"""Exercise 03: Validate and search SKU strings."""

import numpy as np


def main() -> None:
    skus = np.array(["SKU-1001", "SKU-2045", "BAD-22", "SKU-3007", "SKU-X009"])
    has_prefix = np.strings.startswith(skus, "SKU-")
    has_numeric_suffix = np.strings.isdigit(np.strings.partition(skus, "-")[2])
    valid = has_prefix & has_numeric_suffix

    print("EXERCISE 03: STRING VALIDATION")
    print("SKUs:", skus)
    print("Prefix valid:", has_prefix)
    print("Suffix numeric:", has_numeric_suffix)
    print("Valid SKUs:", skus[valid])
    print("Invalid SKUs:", skus[~valid])
    print("Valid SKU lengths:", np.strings.str_len(skus[valid]))
    print("SKU validation completed")


if __name__ == "__main__":
    main()
