"""Exercise 01: Reshape and Resize."""

import numpy as np


def main():
    data = np.arange(1, 13)

    print("Original:", data)

    # 1. Reshape into 3 rows and 4 columns.
    matrix = data.reshape(3, 4)
    print("\n3x4 matrix:\n", matrix)

    # 2. Reshape into 4 rows and 3 columns.
    matrix_4x3 = data.reshape(4, 3)
    print("\n4x3 matrix:\n", matrix_4x3)

    # 3. Reshape into 2x2x3.
    tensor = data.reshape(2, 2, 3)
    print("\n2x2x3 tensor:\n", tensor)

    # 4. Infer one dimension automatically.
    inferred = data.reshape(3, -1)
    print("\nInferred shape:", inferred.shape)

    # 5. Demonstrate np.resize repeating values.
    repeated = np.resize(np.array([1, 2, 3]), (2, 4))
    print("\nnp.resize:\n", repeated)

    # 6. Demonstrate ndarray.resize modifying in-place.
    in_place = np.array([1, 2, 3, 4])
    in_place.resize((2, 3))
    print("\nIn-place resize:\n", in_place)


if __name__ == "__main__":
    main()
