"""Exercise 05: Use variable-width strings with StringDType."""

import numpy as np
from numpy.dtypes import StringDType


def main() -> None:
    descriptions = np.array(
        ["Mouse", "Professional gaming keyboard", "4K ultra-wide monitor"],
        dtype=StringDType(),
    )
    missing_sentinel = "<MISSING>"
    missing_labels = np.array(
        ["Laptop", missing_sentinel, "Mouse"],
        dtype=StringDType(na_object=missing_sentinel),
    )

    print("EXERCISE 05: STRINGDTYPE")
    print("Descriptions:", descriptions)
    print("Dtype:", descriptions.dtype)
    print("Lengths:", np.strings.str_len(descriptions))
    print("Missing-aware labels:", missing_labels)
    print("Missing mask:", missing_labels == missing_sentinel)
    print("Uppercase labels:", np.strings.upper(missing_labels))
    print("Variable-width strings completed")


if __name__ == "__main__":
    main()
