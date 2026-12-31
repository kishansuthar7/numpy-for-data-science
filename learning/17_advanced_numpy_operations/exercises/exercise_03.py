"""Exercise 03: Einstein summation."""

import numpy as np


def main():
    a = np.array([1, 2, 3])
    b = np.array([4, 5, 6])

    print("Dot product:", np.einsum("i,i->", a, b))
    print("Outer product:")
    print(np.einsum("i,j->ij", a, b))

    matrix_a = np.array([[1, 2], [3, 4]])
    matrix_b = np.array([[5, 6], [7, 8]])

    result = np.einsum(
        "ij,jk->ik",
        matrix_a,
        matrix_b,
        optimize=True,
    )

    print("Matrix product:")
    print(result)

    batch_a = np.arange(16).reshape(4, 2, 2)
    batch_b = np.broadcast_to(np.eye(2), (4, 2, 2))

    batch_result = np.einsum(
        "bij,bjk->bik",
        batch_a,
        batch_b,
        optimize=True,
    )

    print("Batch matrix product:")
    print(batch_result)


if __name__ == "__main__":
    main()
