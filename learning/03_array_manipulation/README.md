# Module 03: NumPy Array Manipulation

## Real-world scenario

An e-commerce company receives sales data from multiple stores and reporting
systems. The data must be reshaped, combined, split, and converted into
formats suitable for analysis and machine-learning workflows.

This module demonstrates how NumPy changes array structure while preserving
the relationship between dimensions, element order, and memory behaviour.

## Learning objectives

- Reshape one-dimensional arrays into matrices.
- Distinguish `np.resize()` from `ndarray.resize()`.
- Understand `flatten()` versus `ravel()`.
- Transpose arrays and rearrange axes.
- Concatenate arrays along selected axes.
- Stack arrays using different stacking operations.
- Split arrays into equal or unequal sections.
- Add and remove dimensions.
- Understand copy and view behaviour.
- Combine transformations in an integrated sales workflow.

## Concepts

| Concept | NumPy operation |
|---|---|
| Reshaping | `reshape()` |
| Resizing with repetition | `np.resize()` |
| In-place resizing | `ndarray.resize()` |
| Flattening with a copy | `flatten()` |
| Flattening where possible with a view | `ravel()` |
| Transposition | `.T`, `np.transpose()` |
| Concatenation | `np.concatenate()` |
| Vertical and horizontal stacking | `np.vstack()`, `np.hstack()` |
| General stacking | `np.stack()` |
| Equal splitting | `np.split()` |
| Unequal splitting | `np.array_split()` |
| Adding dimensions | `np.expand_dims()` |
| Removing singleton dimensions | `np.squeeze()` |
| Memory sharing | `np.shares_memory()` |

## Project structure

    03_array_manipulation/
    ├── README.md
    ├── examples/
    │   └── 01_array_manipulation.py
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

    .\.venv\Scripts\python.exe learning\03_array_manipulation\examples\01_array_manipulation.py

## Run all exercises

    $python = ".\.venv\Scripts\python.exe"

    Get-ChildItem learning\03_array_manipulation\exercises -Filter "exercise_*.py" |
        Sort-Object Name |
        ForEach-Object {
            & $python $_.FullName
            if ($LASTEXITCODE -ne 0) {
                throw "Exercise failed: $($_.Name)"
            }
        }

## Important distinctions

### `np.resize()` versus `ndarray.resize()`

`np.resize(array, shape)` returns a resized array. If the requested result
contains more elements than the input, values are repeated.

`array.resize(shape)` changes the original array in place when permitted.

### `flatten()` versus `ravel()`

`flatten()` always returns a copy.

`ravel()` returns a flattened array and may return a view when the memory
layout permits it. Do not assume every `ravel()` result shares memory.

### `split()` versus `array_split()`

`np.split()` requires equal sections.

`np.array_split()` permits unequal section lengths.

### Adding and removing dimensions

`np.expand_dims()` inserts an axis of length one.

`np.squeeze()` removes axes whose length is one. An axis with length greater
than one cannot be removed by `squeeze()`.

## Validation

Run all Module 03 script tests:

    .\.venv\Scripts\python.exe -m pytest tests\test_module_03.py -v

## Key takeaways

- Shape describes how array elements are arranged.
- Reshaping preserves the number of elements.
- Transposition changes axis order.
- Concatenation joins arrays along an existing axis.
- Stacking introduces a new axis.
- Transformations can have different memory behaviour.
- Verify dimensions before combining arrays from different sources.