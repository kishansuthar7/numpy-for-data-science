"""Exercise 07: Expand Dimensions and Squeeze."""

import numpy as np


def main():
    features = np.array([10, 20, 30, 40])

    print("Original:", features)
    print("Original shape:", features.shape)

    # 1. Convert to row vector.
    row_vector = np.expand_dims(features, axis=0)

    print("\nRow vector:\n", row_vector)
    print("Shape:", row_vector.shape)

    # 2. Convert to column vector.
    column_vector = np.expand_dims(features, axis=1)

    print("\nColumn vector:\n", column_vector)
    print("Shape:", column_vector.shape)

    # 3. Add multiple singleton dimensions.
    expanded = features.reshape(1, 4, 1)

    print("\nExpanded shape:", expanded.shape)

    # 4. Remove all singleton dimensions.
    squeezed = np.squeeze(expanded)

    print("\nSqueezed shape:", squeezed.shape)

    # 5. Remove only axis 0.
    restored = np.squeeze(row_vector, axis=0)

    print("\nRestored:", restored)
    print("Restored shape:", restored.shape)


if __name__ == "__main__":
    main()
