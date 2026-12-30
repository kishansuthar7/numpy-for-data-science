"""Exercise 04: Probability Distributions."""

import numpy as np


def describe_distribution(
    name: str,
    values: np.ndarray,
    theoretical_mean: float,
    theoretical_variance: float,
) -> None:
    """Compare simulated statistics with theoretical values."""
    print(f"\n{name}")
    print(f"Sample mean: {np.mean(values):.3f}")
    print(f"Theoretical mean: {theoretical_mean:.3f}")
    print(f"Sample variance: {np.var(values):.3f}")
    print(f"Theoretical variance: {theoretical_variance:.3f}")


def main() -> None:
    rng = np.random.default_rng(seed=42)
    sample_size = 100_000

    print("EXERCISE 04: PROBABILITY DISTRIBUTIONS")
    print("-" * 50)

    # Uniform distribution on [0, 1).
    uniform_values = rng.uniform(0, 1, size=sample_size)
    describe_distribution(
        "Uniform Distribution [0, 1)",
        uniform_values,
        theoretical_mean=0.5,
        theoretical_variance=1 / 12,
    )

    # Normal distribution with mean 100 and standard deviation 15.
    normal_values = rng.normal(100, 15, size=sample_size)
    describe_distribution(
        "Normal Distribution",
        normal_values,
        theoretical_mean=100,
        theoretical_variance=225,
    )

    # Binomial: 10 independent trials, success probability 0.3.
    binomial_values = rng.binomial(10, 0.30, size=sample_size)
    describe_distribution(
        "Binomial Distribution",
        binomial_values,
        theoretical_mean=3,
        theoretical_variance=2.1,
    )

    # Poisson event counts with lambda equal to 20.
    poisson_values = rng.poisson(20, size=sample_size)
    describe_distribution(
        "Poisson Distribution",
        poisson_values,
        theoretical_mean=20,
        theoretical_variance=20,
    )


if __name__ == "__main__":
    main()
