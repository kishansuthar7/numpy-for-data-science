"""Exercise 05: Views, Copies and Memory Layout."""

import numpy as np


def main() -> None:
    matrix = np.arange(1, 13, dtype=np.float64).reshape(3, 4)
    view = matrix[:, 1:3]
    copied = view.copy()
    transposed = matrix.T
    contiguous = np.ascontiguousarray(transposed)

    print("EXERCISE 05: VIEWS, COPIES AND MEMORY LAYOUT")
    print("-" * 55)
    print("Original matrix:\n", matrix)
    print("\nView:\n", view)
    print("Copy:\n", copied)

    print("\nShares memory (view):", np.shares_memory(view, matrix))
    print("Shares memory (copy):", np.shares_memory(copied, matrix))

    view[0, 0] = 999

    print("\nOriginal after modifying view:\n", matrix)
    print("Independent copy remains:\n", copied)

    print("\nOriginal C-contiguous:", matrix.flags.c_contiguous)
    print("Original F-contiguous:", matrix.flags.f_contiguous)
    print("Transpose C-contiguous:", transposed.flags.c_contiguous)
    print("Transpose F-contiguous:", transposed.flags.f_contiguous)
    print("Contiguous copy C-contiguous:", contiguous.flags.c_contiguous)

    print("\nShares memory")
    print("View:", np.shares_memory(view, matrix))
    print("Copy:", np.shares_memory(copied, matrix))


if __name__ == "__main__":
    main()
