"""Exercise 02: Random Sampling and Choice."""

import numpy as np


def main() -> None:
    rng = np.random.default_rng(seed=42)

    products = np.array(["Laptop", "Mouse", "Keyboard", "Monitor"])
    probabilities = np.array([0.50, 0.20, 0.20, 0.10])

    print("EXERCISE 02: RANDOM SAMPLING")
    print("-" * 50)

    sample_with_replacement = rng.choice(
        products,
        size=10,
        replace=True,
    )

    sample_without_replacement = rng.choice(
        products,
        size=4,
        replace=False,
    )

    weighted_sample = rng.choice(
        products,
        size=1000,
        replace=True,
        p=probabilities,
    )

    print("Sample with replacement:", sample_with_replacement)
    print("Sample without replacement:", sample_without_replacement)
    print("Unique products without replacement:", np.unique(sample_without_replacement))

    print("\nWeighted sampling frequencies:")

    for product, probability in zip(products, probabilities, strict=True):
        count = np.sum(weighted_sample == product)
        observed_probability = count / len(weighted_sample)

        print(
            f"{product}: observed={observed_probability:.3f}, "
            f"configured={probability:.2f}"
        )


if __name__ == "__main__":
    main()
