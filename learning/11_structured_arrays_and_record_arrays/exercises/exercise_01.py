"""Exercise 01: Define a structured dtype and inspect its fields."""

import numpy as np


def main() -> None:
    employee_dtype = np.dtype(
        [("employee_id", "i8"), ("department", "U12"), ("salary", "f8")]
    )
    employees = np.array(
        [(101, "Analytics", 65000.0), (102, "Engineering", 82000.0)],
        dtype=employee_dtype,
    )

    print("EXERCISE 01: STRUCTURED DTYPE")
    print("Employees:", employees)
    print("Dtype:", employees.dtype)
    print("Field names:", employees.dtype.names)
    print("Employee count:", employees.size)
    print("Record itemsize:", employees.dtype.itemsize)
    print("Structured dtype creation completed")


if __name__ == "__main__":
    main()
