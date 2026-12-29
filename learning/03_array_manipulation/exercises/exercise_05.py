"""Exercise 05: Stacking Arrays."""

import numpy as np


def main():
    store_a = np.array([100, 150, 200])
    store_b = np.array([120, 170, 220])
    store_c = np.array([130, 180, 230])

    # 1. Vertical stacking.
    vertical = np.vstack((store_a, store_b, store_c))
    print("Vstack:\n", vertical)

    # 2. Horizontal stacking.
    horizontal = np.hstack((store_a, store_b, store_c))
    print("\nHstack:", horizontal)

    # 3. Stack along axis 0.
    stacked_0 = np.stack(
        (store_a, store_b, store_c),
        axis=0,
    )
    print("\nStack axis 0:\n", stacked_0)

    # 4. Stack along axis 1.
    stacked_1 = np.stack(
        (store_a, store_b, store_c),
        axis=1,
    )
    print("\nStack axis 1:\n", stacked_1)

    # 5. Compare shapes.
    print("\nVstack shape:", vertical.shape)
    print("Hstack shape:", horizontal.shape)
    print("Stack axis 0 shape:", stacked_0.shape)
    print("Stack axis 1 shape:", stacked_1.shape)


if __name__ == "__main__":
    main()
