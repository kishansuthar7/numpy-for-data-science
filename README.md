# NumPy for Data Science

A practical, code-first NumPy curriculum covering numerical computing,
data analysis, scientific operations, and mathematical foundations used
in machine learning.

The repository contains 18 learning modules, practical exercises,
automated tests, and an integration capstone.

## Learning objectives

- Understand NumPy arrays, shapes, dimensions, dtypes, and memory.
- Manipulate numerical data using indexing and slicing.
- Restructure arrays and combine datasets.
- Apply statistical and mathematical operations.
- Use broadcasting, vectorization, and universal functions.
- Explore probability, random sampling, and simulation.
- Apply linear algebra to numerical problems.
- Handle missing values, structured arrays, dates, strings, and bytes.
- Explore signal processing, polynomial mathematics, and advanced NumPy.
- Build reproducible and testable numerical projects.

## Curriculum

| Module | Topic |
|---|---|
| 01 | Python Lists vs NumPy Arrays |
| 02 | Indexing and Slicing |
| 03 | Array Manipulation |
| 04 | Statistics and Mathematics |
| 05 | Broadcasting and Vectorization |
| 06 | Random Number Generation and Probability |
| 07 | Linear Algebra |
| 08 | Performance and Numerical Quality |
| 09 | Sorting, Searching, Filtering, and Set Operations |
| 10 | Missing Data and Masked Arrays |
| 11 | Structured Arrays and Record Arrays |
| 12 | NumPy Input and Output |
| 13 | String and Byte Operations |
| 14 | Advanced Date and Time Operations |
| 15 | Fourier Transform and Signal Analysis |
| 16 | Polynomial Mathematics |
| 17 | Advanced NumPy Operations |
| 18 | Integration Capstone: Retail Sales Intelligence |

## Repository structure

    numpy-for-data-science/
    ├── docs/
    │   └── benchmarks/
    ├── learning/
    │   ├── 01_fundamentals/
    │   ├── 02_indexing_and_slicing/
    │   ├── 03_array_manipulation/
    │   ├── 04_statistics_and_mathematics/
    │   ├── 05_broadcasting_and_vectorization/
    │   ├── 06_random_number_generation_and_probability/
    │   ├── 07_linear_algebra/
    │   ├── 08_performance_and_numerical_quality/
    │   ├── 09_sorting_searching_filtering_and_set_operations/
    │   ├── 10_missing_data_and_masked_arrays/
    │   ├── 11_structured_arrays_and_record_arrays/
    │   ├── 12_numpy_input_and_output/
    │   ├── 13_string_and_byte_operations/
    │   ├── 14_advanced_date_and_time_operations/
    │   ├── 15_fourier_transform_and_signal_analysis/
    │   ├── 16_polynomial_mathematics/
    │   ├── 17_advanced_numpy_operations/
    │   └── 18_integration_capstone/
    ├── src/
    │   └── numpy_mastery/
    ├── tests/
    ├── scripts/
    ├── outputs/
    ├── pyproject.toml
    ├── requirements.txt
    ├── requirements-dev.txt
    ├── PROGRESS.md
    └── README.md

## Environment setup

The following commands use Windows PowerShell.

Run them from the repository root:

    python --version

    python -m venv .venv

    .\.venv\Scripts\python.exe -m pip install --upgrade pip

    .\.venv\Scripts\python.exe -m pip install -e . -r requirements-dev.txt

    .\.venv\Scripts\python.exe -c "import numpy as np; print('NumPy:', np.__version__)"

Virtual-environment activation is optional. Calling the environment's
Python executable directly avoids PowerShell execution-policy issues.

## Run learning examples

Module 01:

    .\.venv\Scripts\python.exe learning\01_fundamentals\examples\01_python_lists_vs_numpy_arrays.py

Module 18 capstone:

    .\.venv\Scripts\python.exe learning\18_integration_capstone\run_capstone.py

Refer to each module's README for its execution instructions.

## Tests and quality checks

Run the complete test suite:

    .\.venv\Scripts\python.exe -m pytest -q

Run Ruff linting:

    .\.venv\Scripts\python.exe -m ruff check .

Check formatting:

    .\.venv\Scripts\python.exe -m ruff format --check .

The repository contains multiple levels of testing:

- Smoke tests verify that scripts execute and produce expected output.
- Regression tests target previously identified bugs and edge cases.
- Numerical tests compare selected results against independently computed
  expected values.

Testing coverage is not uniform across all modules. A passing test suite
does not prove that every numerical operation or input combination is correct.
See `tests/README.md` for details.

## Development workflow

1. Understand the real-world scenario represented by the example.
2. Implement concepts in normal Python files.
3. Run examples and interpret their output.
4. Complete and review exercises.
5. Add correctness and edge-case tests.
6. Run Ruff and the complete test suite.
7. Update documentation.
8. Commit a coherent and verified milestone.

## Git workflow

Repository:

https://github.com/kishansuthar7/numpy-for-data-science

Stage only intended changes. Never commit virtual environments, secrets,
caches, or unreviewed generated artifacts.

## License

No license has been added yet. Public availability on GitHub does not
automatically grant an open-source reuse license.
