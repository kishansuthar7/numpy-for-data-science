"""Exercise 03: Transpose and Axis Permutation."""

import numpy as np


def main():
    matrix = np.array(
        [
            [10, 20, 30],
            [40, 50, 60],
        ]
    )

    print("Original matrix:\n", matrix)

    # 1. Transpose using .T.
    print("\nTranspose using .T:\n", matrix.T)

    # 2. Transpose using np.transpose.
    print("\nnp.transpose:\n", np.transpose(matrix))

    # 3. Check shapes.
    print("\nOriginal shape:", matrix.shape)
    print("Transposed shape:", matrix.T.shape)

    # 4. Three-dimensional array.
    tensor = np.arange(1, 25).reshape(2, 3, 4)

    print("\nTensor shape:", tensor.shape)

    # 5. Swap first and last axes.
    swapped = np.transpose(tensor, (2, 1, 0))
    print("Swapped shape:", swapped.shape)

    # 6. Verify element mapping.
    print("\nOriginal [1, 2, 3]:", tensor[1, 2, 3])
    print("Transposed [3, 2, 1]:", swapped[3, 2, 1])


if __name__ == "__main__":
    main()
