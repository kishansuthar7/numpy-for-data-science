"""Exercise 05: Inverse and Identity Matrices."""

import numpy as np


def main() -> None:
    matrix = np.array([[4, 7], [2, 6]], dtype=np.float64)
    singular_matrix = np.array([[1, 2], [2, 4]], dtype=np.float64)

    print("EXERCISE 05: MATRIX INVERSE")
    print("-" * 45)

    inverse = np.linalg.inv(matrix)
    identity = np.eye(2)

    print("Original matrix:\n", matrix)
    print("Determinant:", np.linalg.det(matrix))
    print("Inverse:\n", inverse)
    print("\nIdentity matrix:\n", identity)
    print("\nA @ inverse:\n", matrix @ inverse)

    print(
        "Is product approximately identity?",
        np.allclose(matrix @ inverse, identity),
    )

    print("\nDiagonal matrix:\n", np.diag([10, 20, 30]))
    print("Diagonal of original matrix:", np.diag(matrix))

    print("\nAttempting inverse of singular matrix:")

    try:
        singular_inverse = np.linalg.inv(singular_matrix)
        print(singular_inverse)
    except np.linalg.LinAlgError:
        print("Cannot calculate inverse: matrix is singular.")


if __name__ == "__main__":
    main()
