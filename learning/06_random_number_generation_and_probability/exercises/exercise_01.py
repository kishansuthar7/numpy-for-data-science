"""Exercise 01: Random Number Generation and Reproducibility."""

import numpy as np


def main() -> None:
    print("EXERCISE 01: RANDOM NUMBER GENERATION")
    print("-" * 50)

    rng = np.random.default_rng(seed=42)

    print("Five random floats:", rng.random(5))
    print("Ten random integers from 1 to 6:", rng.integers(1, 7, size=10))
    print("Uniform values from 10 to 50:", rng.uniform(10, 50, size=5))

    first_rng = np.random.default_rng(seed=100)
    second_rng = np.random.default_rng(seed=100)

    first_values = first_rng.random(10)
    second_values = second_rng.random(10)

    print("\nFirst seeded array:", first_values)
    print("Second seeded array:", second_values)
    print("Arrays are identical:", np.array_equal(first_values, second_values))

    print("\nInteger range check:")
    values = rng.integers(1, 7, size=1000)

    print("Minimum:", np.min(values))
    print("Maximum:", np.max(values))
    print("Unique values:", np.unique(values))


if __name__ == "__main__":
    main()
