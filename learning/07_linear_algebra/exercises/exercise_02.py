"""Exercise 02: Matrix Arithmetic and Shapes."""

import numpy as np


def main() -> None:
    matrix_a = np.array([[1, 2, 3], [4, 5, 6]])
    matrix_b = np.array([[6, 5, 4], [3, 2, 1]])

    print("EXERCISE 02: MATRIX ARITHMETIC")
    print("-" * 45)

    print("Matrix A:\n", matrix_a)
    print("Matrix B:\n", matrix_b)
    print("A shape:", matrix_a.shape)
    print("B shape:", matrix_b.shape)
    print("A + B:\n", matrix_a + matrix_b)
    print("A - B:\n", matrix_a - matrix_b)
    print("A * B (element-wise):\n", matrix_a * matrix_b)
    print("A * 2:\n", matrix_a * 2)
    print("Transpose of A:\n", matrix_a.T)
    print("Transpose shape:", matrix_a.T.shape)

    print("Total of A:", np.sum(matrix_a))
    print("Row-wise totals:", np.sum(matrix_a, axis=1))
    print("Column-wise totals:", np.sum(matrix_a, axis=0))


if __name__ == "__main__":
    main()
