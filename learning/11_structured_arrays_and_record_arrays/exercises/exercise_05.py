"""Exercise 05: Convert a structured array to a recarray view."""

import numpy as np


def main() -> None:
    dtype = np.dtype([("employee_id", "i4"), ("name", "U12"), ("salary", "f8")])
    employees = np.array(
        [(101, "Asha", 65000.0), (102, "Ravi", 72000.0)],
        dtype=dtype,
    )
    records = employees.view(np.recarray)

    print("EXERCISE 05: RECORD ARRAY")
    print("Structured field:", employees["salary"])
    print("Attribute field:", records.salary)
    print("Record-array class:", type(records).__name__)
    print("Same underlying data:", np.shares_memory(employees, records))
    print("Record-array conversion completed")


if __name__ == "__main__":
    main()
