"""Module 06: Random Number Generation and Probability.

Scenario:
Explore random sampling, probability distributions, Monte Carlo
simulation, and retail inventory demand.
"""

import numpy as np


def print_distribution_summary(
    name: str,
    values: np.ndarray,
) -> None:
    """Print descriptive statistics for a simulated distribution."""
    print(f"\n{name}")
    print(f"Mean: {np.mean(values):.3f}")
    print(f"Standard deviation: {np.std(values):.3f}")
    print(f"Minimum: {np.min(values)}")
    print(f"Maximum: {np.max(values)}")


def simulate_inventory(
    rng: np.random.Generator,
    products: np.ndarray,
    daily_mean_demand: np.ndarray,
    daily_stock: np.ndarray,
    simulated_days: int,
) -> None:
    """Simulate independent Poisson demand for each product."""
    demand = rng.poisson(
        lam=daily_mean_demand[:, np.newaxis],
        size=(len(products), simulated_days),
    )

    available_stock = daily_stock[:, np.newaxis]
    units_fulfilled = np.minimum(demand, available_stock)
    units_lost = np.maximum(demand - available_stock, 0)

    stockout_probability = np.mean(demand > available_stock, axis=1)

    total_demand = np.sum(demand, axis=1)
    total_fulfilled = np.sum(units_fulfilled, axis=1)
    total_lost = np.sum(units_lost, axis=1)

    fill_rate = np.divide(
        total_fulfilled,
        total_demand,
        out=np.full(total_demand.shape, np.nan, dtype=np.float64),
        where=total_demand > 0,
    )
    availability = 1 - stockout_probability

    print("\n8. RETAIL INVENTORY SIMULATION")
    print(f"Simulated days: {simulated_days}")

    for index, product in enumerate(products):
        print(f"\n{product}")
        print(f"Average daily demand: {np.mean(demand[index]):.2f}")
        print(f"Daily stock level: {daily_stock[index]}")
        print(f"Stockout probability: {stockout_probability[index]:.2%}")
        print(f"Availability: {availability[index]:.2%}")
        if np.isnan(fill_rate[index]):
            fill_rate_display = "N/A (no demand)"
        else:
            fill_rate_display = f"{fill_rate[index]:.2%}"
        print(f"Fill rate: {fill_rate_display}")
        print(f"Total units lost: {total_lost[index]}")


def main() -> None:
    rng = np.random.default_rng(seed=42)

    print("=" * 65)
    print("       RANDOM NUMBER GENERATION AND PROBABILITY")
    print("=" * 65)

    # 1. RANDOM NUMBER GENERATION
    print("\n1. RANDOM NUMBER GENERATION")
    print("Random floats:", rng.random(5))
    print("Random integers:", rng.integers(1, 7, size=10))
    print("Uniform random values:", rng.uniform(10, 20, size=5))

    # 2. RANDOM SAMPLING
    print("\n2. RANDOM SAMPLING")
    products = np.array(["Laptop", "Mouse", "Keyboard", "Monitor"])

    print("Sample with replacement:")
    print(rng.choice(products, size=6, replace=True))

    print("Sample without replacement:")
    print(rng.choice(products, size=4, replace=False))

    probabilities = np.array([0.50, 0.20, 0.20, 0.10])
    print("Weighted sample:")
    print(rng.choice(products, size=10, p=probabilities))

    # 3. SHUFFLING AND PERMUTATION
    print("\n3. SHUFFLING AND PERMUTATION")
    original = np.arange(1, 11)

    shuffled = original.copy()
    rng.shuffle(shuffled)

    permuted = rng.permutation(original)

    print("Original:", original)
    print("Shuffled:", shuffled)
    print("Permutation:", permuted)

    # 4. PROBABILITY DISTRIBUTIONS
    print("\n4. PROBABILITY DISTRIBUTIONS")

    uniform_values = rng.uniform(0, 1, size=10_000)
    normal_values = rng.normal(100, 15, size=10_000)
    binomial_values = rng.binomial(10, 0.30, size=10_000)
    poisson_values = rng.poisson(20, size=10_000)

    print_distribution_summary("Uniform Distribution", uniform_values)
    print_distribution_summary("Normal Distribution", normal_values)
    print_distribution_summary("Binomial Distribution", binomial_values)
    print_distribution_summary("Poisson Distribution", poisson_values)

    # 5. EMPIRICAL PROBABILITY
    print("\n5. COIN TOSS SIMULATION")
    coin_flips = rng.choice(["Heads", "Tails"], size=100_000)

    heads_probability = np.mean(coin_flips == "Heads")
    tails_probability = np.mean(coin_flips == "Tails")

    print(f"Estimated P(Heads): {heads_probability:.4f}")
    print(f"Estimated P(Tails): {tails_probability:.4f}")
    print("Theoretical probability of Heads: 0.5000")

    # 6. MONTE CARLO DICE SIMULATION
    print("\n6. MONTE CARLO DICE SIMULATION")
    dice_rolls = rng.integers(1, 7, size=(100_000, 2))
    dice_sums = np.sum(dice_rolls, axis=1)

    probability_seven = np.mean(dice_sums == 7)
    probability_ten_or_more = np.mean(dice_sums >= 10)

    print(f"Estimated P(Sum = 7): {probability_seven:.4f}")
    print(f"Theoretical P(Sum = 7): {6 / 36:.4f}")
    print(f"Estimated P(Sum >= 10): {probability_ten_or_more:.4f}")
    print(f"Theoretical P(Sum >= 10): {6 / 36:.4f}")

    # 7. REPRODUCIBILITY
    print("\n7. REPRODUCIBILITY")
    first_rng = np.random.default_rng(123)
    second_rng = np.random.default_rng(123)

    first_result = first_rng.integers(1, 101, size=5)
    second_result = second_rng.integers(1, 101, size=5)

    print("First generator:", first_result)
    print("Second generator:", second_result)
    print("Identical results:", np.array_equal(first_result, second_result))

    # 8. INVENTORY SIMULATION
    inventory_products = np.array(["Laptop", "Mouse", "Keyboard"])
    mean_demand = np.array([12, 25, 8])
    stock_levels = np.array([15, 22, 10])

    simulate_inventory(
        rng,
        inventory_products,
        mean_demand,
        stock_levels,
        simulated_days=10_000,
    )

    print("\n" + "=" * 65)
    print("ANALYSIS COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    main()
