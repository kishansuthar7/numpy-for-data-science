# Automated Tests

## Run the complete suite

Run from the repository root:

    .\.venv\Scripts\python.exe -m pytest -q

Run an individual test file:

    .\.venv\Scripts\python.exe -m pytest tests\test_module_03.py -v

## Test categories

The repository uses multiple types of tests. They should not be treated
as interchangeable.

### 1. Script smoke tests

Smoke tests execute a learning example or exercise in a separate Python
process. They verify that:

- The script finishes without an unhandled exception.
- Its exit code indicates success.
- A selected expected output marker is present.

Examples include `test_learning_scripts.py`, `test_module_03.py`,
`test_module_04.py`, `test_module_05.py`, and `test_module_08.py`
through `test_module_14.py`.

A smoke test does not independently prove that every numerical result
is correct.

### 2. Focused regression tests

Regression tests target specific functions or previously discovered bugs.

Examples:

- `test_module_01_02.py`: byte-formatting boundaries and the Module 02
  June-sales classification threshold.
- `test_module_06.py`: zero-demand and positive-demand inventory fill rates.
- `test_module_08_numerical.py`: transform input validation, multidimensional
  shape preservation, loop/vectorized equivalence, and benchmark repeat counts.
- `test_module_18.py`: validation, date continuity, missing values,
  aggregation, rolling calculations, forecasting, and report saving.

### 3. Numerical and edge-case tests

Numerical operations should be tested against independently computed
expected values, not only against printed output.

For floating-point arrays, use assertions such as:

    np.testing.assert_allclose(actual, expected)

Use exact equality for integer values, dimensions, and other exact results.

Important edge cases include:

- Empty and single-element arrays.
- Zero denominators.
- Unexpected dimensions and incompatible shapes.
- Missing, infinite, and invalid values.
- Duplicate and non-chronological dates.
- Singular matrices and unstable calculations.
- Dtype conversion and precision loss.
- View, copy, and memory-sharing behaviour.

## Current coverage limitations

Coverage is not uniform across the curriculum.

- Module 07 does not yet have a dedicated test file.
- Modules 09–14 primarily have process-level smoke tests. Module 08 also has focused numerical regression tests.
- Modules 15–18 have comparatively stronger numerical assertions.
- Modules 02–06 have smoke tests and selected regression tests, but not
  comprehensive numerical coverage.

A passing test suite means tested cases passed. It does not establish
that every function, input combination, or numerical edge case is correct.

## Quality checks

Ruff linting:

    .\.venv\Scripts\python.exe -m ruff check .

Formatting verification:

    .\.venv\Scripts\python.exe -m ruff format --check .

Complete test suite:

    .\.venv\Scripts\python.exe -m pytest -q

## Test-writing principles

1. Test observable behaviour.
2. Derive expected numerical results independently.
3. Include normal, boundary, invalid-input, and edge cases.
4. Use fixed seeds for random tests.
5. Avoid tests that pass only because a completion message is printed.
6. Keep tests focused on one behaviour.
7. Include diagnostic assertion messages where useful.