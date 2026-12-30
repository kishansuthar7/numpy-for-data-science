"""Exercise 03: Dot, Inner and Matrix Products."""

import numpy as np


def main() -> None:
    vector_a = np.array([1, 2, 3])
    vector_b = np.array([4, 5, 6])

    matrix_a = np.array([[1, 2, 3], [4, 5, 6]])
    matrix_b = np.array([[7, 8], [9, 10], [11, 12]])

    print("EXERCISE 03: DOT AND MATRIX PRODUCTS")
    print("-" * 50)

    print("Vector dot product:", np.dot(vector_a, vector_b))
    print("Vector inner product:", np.inner(vector_a, vector_b))

    print("\nMatrix A shape:", matrix_a.shape)
    print("Matrix B shape:", matrix_b.shape)

    result_at = matrix_a @ matrix_b
    result_dot = np.dot(matrix_a, matrix_b)
    result_matmul = np.matmul(matrix_a, matrix_b)

    print("\nA @ B:\n", result_at)
    print("np.dot(A, B):\n", result_dot)
    print("np.matmul(A, B):\n", result_matmul)

    print("\nAll results equal:", np.array_equal(result_at, result_matmul))
    print("Result shape:", result_at.shape)

    print("\nA multiplied by A transpose:\n", matrix_a @ matrix_a.T)
    print("Result shape:", (matrix_a @ matrix_a.T).shape)


if __name__ == "__main__":
    main()
