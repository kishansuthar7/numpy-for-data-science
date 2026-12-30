# Module 09: Sorting, Searching, Filtering and Set Operations

## Overview

This module covers ordering, ranking, selecting, searching, filtering,
frequency analysis, and comparing one-dimensional collections with NumPy.

The practical scenario is a retail analytics system. Each row represents a
transaction; arrays hold transaction IDs, store codes, product codes, units,
unit prices, and calculated revenue.

## Learning Objectives

- Sort one-dimensional and multidimensional arrays.
- Understand in-place sorting versus returning a sorted copy.
- Filter data with boolean masks, `where()`, and `nonzero()`.
- Reorder related arrays safely with `argsort()`.
- Select top-K values efficiently with `argpartition()`.
- Find insertion positions in sorted arrays with `searchsorted()`.
- Apply multi-key ordering with `lexsort()`.
- Count categories and map values with `unique()`.
- Compare collections using NumPy set operations.

## Topics Covered

| Topic | NumPy concepts |
|---|---|
| Sorting | `sort`, `ndarray.sort`, axis, stable ordering |
| Filtering | Boolean masks, `where`, `nonzero` |
| Ranking | `argsort`, indirect sorting |
| Top-K | `argpartition` and final ordering |
| Searching | `searchsorted`, insertion side |
| Multi-key ordering | `lexsort`, primary and secondary keys |
| Frequency analysis | `unique`, `return_counts`, `return_inverse` |
| Set operations | `isin`, `intersect1d`, `union1d`, `setdiff1d`, `setxor1d` |

## Project Structure

    09_sorting_searching_filtering_and_set_operations/
    ├── README.md
    ├── examples/
    │   └── 01_sorting_searching_filtering_and_set_operations.py
    └── exercises/
        ├── exercise_01.py through exercise_08.py

## Execution

Run from the repository root:

    .\.venv\Scripts\python.exe learning\09_sorting_searching_filtering_and_set_operations\examples\01_sorting_searching_filtering_and_set_operations.py

## Important Notes

- `np.sort()` returns a sorted copy; `array.sort()` changes the original array.
- For a 2D array, `axis=0` sorts each column and `axis=1` sorts each row.
- `argsort()` returns indexes, not sorted values. Apply those indexes to every
  related array to preserve row alignment.
- Use `kind="stable"` when equal keys must retain their original relative order.
- `argpartition()` selects a partition, not a fully sorted result. Sort the
  selected subset afterward when ranked output is required.
- When values tie at the top-K boundary, `argpartition()` may select any
  members of that tie. Define a tie policy when deterministic membership matters.
- `searchsorted()` expects the searched array to already be sorted.
- In `lexsort()`, the last key is the primary key.
- `unique()` and the 1D set operations return sorted unique values.
- `np.isin()` returns a boolean mask in the original input order.
- Set operations discard duplicate multiplicity; they are not multiset operations.

## Practical Project

Retail Transaction Discovery and Ranking:

- Find high-value transactions using boolean masks.
- Rank transactions while keeping IDs and store labels aligned.
- Select the three largest transactions.
- Search revenue thresholds in sorted revenue data.
- Sort by store, revenue, and transaction ID.
- Count product frequency.
- Compare product catalogs between stores.

## Quality Checks

    .\.venv\Scripts\python.exe -m ruff format learning\09_sorting_searching_filtering_and_set_operations tests\test_module_09.py
    .\.venv\Scripts\python.exe -m ruff check learning\09_sorting_searching_filtering_and_set_operations tests\test_module_09.py
    .\.venv\Scripts\python.exe -m pytest -q