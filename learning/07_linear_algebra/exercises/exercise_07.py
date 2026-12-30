"""Exercise 07: Eigenvalues and Eigenvectors."""

import numpy as np


def main() -> None:
    matrix = np.array(
        [
            [4, 1],
            [2, 3],
        ],
        dtype=np.float64,
    )

    print("EXERCISE 07: EIGENVALUES AND EIGENVECTORS")
    print("-" * 55)

    eigenvalues, eigenvectors = np.linalg.eig(matrix)

    print("Original matrix:\n", matrix)
    print("\nEigenvalues:", eigenvalues)
    print("\nEigenvectors:\n", eigenvectors)

    for index, eigenvalue in enumerate(eigenvalues):
        vector = eigenvectors[:, index]

        left_side = matrix @ vector
        right_side = eigenvalue * vector

        print(f"\nEigenvalue {index + 1}: {eigenvalue:.4f}")
        print("A @ v:", left_side)
        print("lambda * v:", right_side)
        print("Verified:", np.allclose(left_side, right_side))

    print("\nEigenvalues sorted:", np.sort(eigenvalues))


if __name__ == "__main__":
    main()
