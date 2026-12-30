"""Exercise 07: Sampling Distribution and Central Limit Theorem."""

import numpy as np


def main() -> None:
    rng = np.random.default_rng(seed=42)

    population = np.arange(1, 7)
    sample_size = 30
    number_of_samples = 10_000

    print("EXERCISE 07: SAMPLING DISTRIBUTION AND CLT")
    print("-" * 55)

    population_mean = np.mean(population)
    population_std = np.std(population)

    samples = rng.integers(
        1,
        7,
        size=(number_of_samples, sample_size),
    )

    sample_means = np.mean(samples, axis=1)

    theoretical_standard_error = population_std / np.sqrt(sample_size)

    print("Population:", population)
    print("Population mean:", population_mean)
    print("Population standard deviation:", population_std)

    print("\nSampling details:")
    print("Number of samples:", number_of_samples)
    print("Observations per sample:", sample_size)
    print("Sample matrix shape:", samples.shape)

    print("\nSampling distribution of sample means:")
    print("Mean of sample means:", np.mean(sample_means))
    print("Theoretical mean:", population_mean)
    print("Standard deviation of sample means:", np.std(sample_means))
    print("Theoretical standard error:", theoretical_standard_error)

    print("\nFirst 10 sample means:")
    print(sample_means[:10])

    print(
        "\nThe Central Limit Theorem describes how the sampling "
        "distribution of sample means becomes approximately normal "
        "under suitable conditions as sample size increases."
    )


if __name__ == "__main__":
    main()
