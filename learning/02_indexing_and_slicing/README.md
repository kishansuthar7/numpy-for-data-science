# Module 02: NumPy Indexing and Slicing

## Real-world scenario

A retail company stores monthly sales for multiple products in a
two-dimensional NumPy array.

Each row represents a product. Each column represents a month.
Each value represents units sold.

The objective is to retrieve values, select ranges, filter products,
and understand how NumPy indexing affects memory.

## Learning objectives

- Retrieve values through positive and negative indexing.
- Select rows and columns using slicing.
- Extract submatrices.
- Select non-contiguous rows using fancy indexing.
- Filter data using Boolean masks.
- Classify data using `np.where()`.
- Understand views and copies.
- Verify memory sharing using `np.shares_memory()`.

## Concepts

| Concept | NumPy operation |
|---|---|
| Positive indexing | `array[row, column]` |
| Negative indexing | `array[-1, -1]` |
| Row slicing | `array[start:stop, :]` |
| Column slicing | `array[:, start:stop]` |
| Submatrix selection | `array[row_slice, column_slice]` |
| Fancy indexing | `array[[0, 2, 4], :]` |
| Boolean indexing | `array[boolean_mask]` |
| Conditional classification | `np.where()` |
| Memory sharing | `np.shares_memory()` |

## Project structure

    02_indexing_and_slicing/
    ├── README.md
    ├── examples/
    │   └── 01_indexing_and_slicing.py
    └── exercises/
        ├── exercise_01.py
        ├── exercise_02.py
        ├── exercise_03.py
        ├── exercise_04.py
        ├── exercise_05.py
        ├── exercise_06.py
        ├── exercise_07.py
        └── exercise_08.py

## Run the main example

From the repository root:

    .\.venv\Scripts\python.exe learning\02_indexing_and_slicing\examples\01_indexing_and_slicing.py

## Run all exercises

    $python = ".\.venv\Scripts\python.exe"

    Get-ChildItem learning\02_indexing_and_slicing\exercises -Filter "exercise_*.py" |
        Sort-Object Name |
        ForEach-Object {
            & $python $_.FullName
            if ($LASTEXITCODE -ne 0) {
                throw "Exercise failed: $($_.Name)"
            }
        }

## Classification rule

The main example classifies June sales strictly greater than 200 units as
`High Performer`.

| June sales | Classification |
|---:|---|
| 199 | Standard |
| 200 | Standard |
| 201 | High Performer |

The Boolean mask and text labels share the same classification function,
`classify_june_sales()`, so they cannot silently apply different thresholds.

## Views versus copies

Basic slicing generally returns a view when possible. A view shares memory
with its source array, so modifying it can also modify the original data.

Calling `.copy()` creates an independent array.

Memory behaviour can depend on the operation and array layout. Check it
when it matters:

    np.shares_memory(original, selected)

## Validation

Run the Module 02 regression test:

    .\.venv\Scripts\python.exe -m pytest tests\test_module_01_02.py -v

The shared test file also checks the Module 01 byte formatter.

## Key takeaways

- Indexing retrieves individual elements; slicing selects ranges.
- Boolean masks are useful for filtering.
- Fancy indexing selects non-contiguous positions.
- A view may share memory with its source.
- Use `.copy()` when an independent copy is required.
- Keep classification conditions consistent.