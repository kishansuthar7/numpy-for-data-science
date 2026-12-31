# Module 17 — Advanced NumPy Operations

## Real-world scenario: Retail Sales Intelligence

We will analyze daily sales of multiple products.

Topics:
1. Universal function methods: reduce, accumulate, reduceat, outer.
2. Repeated-index aggregation using np.add.at.
3. Advanced broadcasting.
4. Einstein summation using np.einsum.
5. Batch matrix multiplication.
6. Sliding window views.
7. Top-k selection using argpartition.
8. take_along_axis and put_along_axis.
9. apply_along_axis and np.vectorize.
10. Integrated retail sales analysis.

## Key concepts

### Ufunc methods
- reduce: combines values.
- accumulate: calculates cumulative results.
- reduceat: reduces indexed segments.
- outer: applies an operation to every pair.

### Repeated-index aggregation
Use np.add.at when repeated indices must all contribute.

### Einstein summation
Use np.einsum for dot products, matrix multiplication,
outer products and batch operations.

### Sliding windows
Use sliding_window_view for rolling statistics.
The windows overlap and share memory with the original array.

### Top-k selection
Use argpartition for candidate selection and argsort
to order only those candidates.

### Performance
Prefer native NumPy operations over Python loops.
np.vectorize is convenient but is not a performance optimization.

## Run commands

Main example:

.\.venv\Scripts\python.exe learning\17_advanced_numpy_operations\examples\01_advanced_numpy_operations.py

Exercise:

.\.venv\Scripts\python.exe learning\17_advanced_numpy_operations\exercises\exercise_01.py

Tests:

.\.venv\Scripts\python.exe -m pytest tests\test_module_17.py -v