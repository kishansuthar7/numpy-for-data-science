"""Exercise 04: Transpose, Determinant and Matrix Rank."""

import numpy as np


def main() -> None:
    matrix = np.array([[4, 2], [1, 3]], dtype=np.float64)

    singular_matrix = np.array([[1, 2], [2, 4]], dtype=np.float64)

    rectangular_matrix = np.array(
        [[1, 2, 3], [4, 5, 6]],
        dtype=np.float64,
    )

    print("EXERCISE 04: TRANSPOSE, DETERMINANT AND RANK")
    print("-" * 55)

    print("Original matrix:\n", rectangular_matrix)
    print("Original shape:", rectangular_matrix.shape)
    print("Transpose:\n", rectangular_matrix.T)
    print("Transpose shape:", rectangular_matrix.T.shape)

    print("\nSquare matrix:\n", matrix)
    print("Determinant:", np.linalg.det(matrix))
    print("Rank:", np.linalg.matrix_rank(matrix))

    print("\nSingular matrix:\n", singular_matrix)
    print("Determinant:", np.linalg.det(singular_matrix))
    print("Rank:", np.linalg.matrix_rank(singular_matrix))

    print(
        "\nA zero determinant indicates that a square matrix "
        "is singular and has no ordinary inverse."
    )


if __name__ == "__main__":
    main()
