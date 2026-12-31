# Module 13: String and Byte Operations

## Overview

This module covers NumPy's vectorized string and byte operations. The
practical scenario is cleaning retail product names, store labels, SKU
codes, and category values before analysis.

## Learning Objectives

- Understand fixed-width Unicode and byte-string dtypes.
- Recognize and prevent fixed-width string truncation.
- Use `numpy.strings` universal functions for vectorized text operations.
- Normalize whitespace, case, separators, and labels.
- Search and validate product codes.
- Split delimited identifiers with `partition` and `rpartition`.
- Work with variable-width strings using `StringDType`.
- Encode Unicode strings to bytes and decode them safely.
- Compare strings and build vectorized labels.
- Build a repeatable retail text-cleaning pipeline.

## Topics Covered

| Topic | NumPy concepts |
|---|---|
| Fixed-width strings | `str_`, `bytes_`, `U`, `S`, truncation |
| Variable-width strings | `np.dtypes.StringDType` |
| Cleaning | `strip`, `lower`, `upper`, `replace`, `title` |
| Validation | `startswith`, `endswith`, `isdigit`, `isalpha`, `isalnum` |
| Search | `find`, `count`, `str_len` |
| Splitting | `partition`, `rpartition` |
| Encoding | `encode`, `decode`, UTF-8 |
| Comparisons | `equal`, `not_equal`, `greater`, `less` |
| Integration | Retail product and SKU cleaning |

## Project Structure

    13_string_and_byte_operations/
    ├── README.md
    ├── examples/
    │   └── 01_string_and_byte_operations.py
    └── exercises/
        ├── exercise_01.py through exercise_08.py

## Execution

    .\.venv\Scripts\python.exe learning\13_string_and_byte_operations\examples\01_string_and_byte_operations.py

## Important Notes

- `numpy.str_` (`U`) stores fixed-width Unicode strings.
- `numpy.bytes_` (`S`) stores fixed-width byte strings.
- Fixed-width strings can truncate longer values when the width is too small.
- NumPy 2.0 introduced `np.strings` as the modern string ufunc namespace.
- `np.char` is the older string API; prefer `np.strings` in NumPy 2.x projects.
- `StringDType` stores variable-width UTF-8 strings and does not put the string
  payload in the main ndarray data buffer.
- `StringDType` supports an explicit missing sentinel. This module uses a
  dedicated string sentinel so string ufuncs can process the array predictably;
  empty strings are not automatically missing. NaN-like sentinels can have
  operation-specific behavior and should be tested with the chosen ufunc.
- Unicode text must be encoded before it can be represented as bytes.
- UTF-8 is appropriate for Unicode text; do not decode arbitrary binary data
  as UTF-8 unless its encoding is known.
- `np.strings` applies the same operation element-wise; it is not a full
  regular-expression engine, tokenizer, or natural-language-processing system.
- For complex parsing, locale-aware rules, or large tabular text workflows,
  Python's `re` module or Pandas may be more appropriate.

## Practical Project

Retail Text-Cleaning Pipeline:

- Normalize product names and store labels.
- Clean SKU separators and whitespace.
- Validate numeric-looking product codes.
- Search for category keywords.
- Use variable-width strings for inconsistent labels.
- Encode and decode UTF-8 text.
- Generate normalized product keys.
- Report rejected or malformed labels.

## Quality Checks

    .\.venv\Scripts\python.exe -m ruff format learning\13_string_and_byte_operations tests\test_module_13.py
    .\.venv\Scripts\python.exe -m ruff check learning\13_string_and_byte_operations tests\test_module_13.py
    .\.venv\Scripts\python.exe -m pytest -q