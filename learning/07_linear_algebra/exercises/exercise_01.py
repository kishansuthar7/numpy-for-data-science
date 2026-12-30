"""Exercise 01: Vector Operations and Norms."""

import numpy as np


def main() -> None:
    vector_a = np.array([3, 4, 5], dtype=np.float64)
    vector_b = np.array([1, 2, 3], dtype=np.float64)

    print("EXERCISE 01: VECTOR OPERATIONS")
    print("-" * 45)

    print("Vector A:", vector_a)
    print("Vector B:", vector_b)
    print("Addition:", vector_a + vector_b)
    print("Subtraction:", vector_a - vector_b)
    print("Element-wise multiplication:", vector_a * vector_b)
    print("Scalar multiplication:", vector_a * 5)
    print("L1 norm of A:", np.linalg.norm(vector_a, ord=1))
    print("L2 norm of A:", np.linalg.norm(vector_a))
    print("Infinity norm of A:", np.linalg.norm(vector_a, ord=np.inf))

    unit_vector = vector_a / np.linalg.norm(vector_a)

    print("Unit vector of A:", unit_vector)
    print("Unit vector norm:", np.linalg.norm(unit_vector))


if __name__ == "__main__":
    main()
