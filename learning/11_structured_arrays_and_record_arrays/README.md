# Module 11: Structured Arrays and Record Arrays

## Overview

This module introduces NumPy structured dtypes for fixed-layout records
whose fields can have different data types.

The practical scenario is retail transaction data: each record contains
an ID, store, product, units, unit price, and discount rate.

## Learning Objectives

- Understand homogeneous ndarrays versus structured arrays.
- Define structured dtypes using named fields and explicit data types.
- Create structured arrays from records and column arrays.
- Access individual fields and select multiple fields.
- Filter records while keeping field relationships intact.
- Sort records by one or multiple fields.
- Use argsort with structured fields.
- Convert to recarray and understand attribute-access limitations.
- Build nested structured dtypes.
- Inspect field offsets, itemsize, and aligned dtypes.
- Add and remove fields with numpy.lib.recfunctions.

## Topics Covered

| Topic | NumPy concepts |
|---|---|
| Structured dtype | np.dtype, field names, formats |
| Creation | np.array, np.rec.fromarrays |
| Field access | records["field"], multi-field views |
| Filtering | Boolean masks on named fields |
| Sorting | np.sort(order=...), np.argsort(order=...) |
| Record arrays | np.recarray, .view(np.recarray) |
| Nested fields | Nested dtype definitions |
| Memory layout | fields, offsets, itemsize, align=True |
| Field helpers | append_fields, drop_fields |

## Project Structure

    11_structured_arrays_and_record_arrays/
    ├── README.md
    ├── examples/
    │   └── 01_structured_arrays_and_record_arrays.py
    └── exercises/
        ├── exercise_01.py through exercise_08.py

## Execution

    .\.venv\Scripts\python.exe learning\11_structured_arrays_and_record_arrays\examples\01_structured_arrays_and_record_arrays.py

## Important Notes

- Ordinary NumPy arrays generally use one dtype for all elements.
- Structured arrays define a fixed dtype with named fields and may mix field types.
- A structured array is still an ndarray; its records have a structured dtype.
- records["field"] returns the values for one field.
- Multi-field selection preserves the selected field names and values.
- Sorting records by fields uses order=.
- argsort returns indexes; apply the same indexes to related arrays when data is stored separately.
- recarray allows attribute-style field access, but ordinary field access is explicit and less ambiguous.
- A field name that collides with an ndarray attribute may not be accessible through dot notation.
- Nested fields are useful for fixed-layout records but can make access more complex.
- align=True may add padding bytes. Offsets and itemsize can depend on platform alignment rules.
- numpy.lib.recfunctions provides helpers such as append_fields and drop_fields.
- Structured arrays are useful for fixed-layout numerical records and interoperability. They are not a general replacement for Pandas DataFrames; DataFrames provide richer tabular operations.

## Practical Project

Retail Transaction Record System:

- Store transactions in a structured dtype.
- Access transaction, product, and store fields.
- Calculate net revenue after discount.
- Filter high-value transactions.
- Sort by store and revenue.
- Convert to a record array for attribute-style access.
- Represent nested customer information.
- Inspect memory offsets and aligned layout.
- Append and drop calculated fields.

## Quality Checks

    .\.venv\Scripts\python.exe -m ruff format learning\11_structured_arrays_and_record_arrays tests\test_module_11.py
    .\.venv\Scripts\python.exe -m ruff check learning\11_structured_arrays_and_record_arrays tests\test_module_11.py
    .\.venv\Scripts\python.exe -m pytest -q