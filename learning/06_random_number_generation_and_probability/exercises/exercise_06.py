"""Exercise 06: Monte Carlo Simulation with Two Dice."""

import numpy as np


def main() -> None:
    rng = np.random.default_rng(seed=42)
    trials = 200_000

    print("EXERCISE 06: MONTE CARLO DICE SIMULATION")
    print("-" * 50)

    dice = rng.integers(1, 7, size=(trials, 2))
    sums = np.sum(dice, axis=1)

    probability_seven = np.mean(sums == 7)
    probability_two = np.mean(sums == 2)
    probability_ten_or_more = np.mean(sums >= 10)

    print("Total simulated rolls:", trials)
    print("\nProbability of sum equal to 7:")
    print(f"Estimated: {probability_seven:.4f}")
    print(f"Theoretical: {6 / 36:.4f}")

    print("\nProbability of sum equal to 2:")
    print(f"Estimated: {probability_two:.4f}")
    print(f"Theoretical: {1 / 36:.4f}")

    print("\nProbability of sum at least 10:")
    print(f"Estimated: {probability_ten_or_more:.4f}")
    print(f"Theoretical: {6 / 36:.4f}")

    frequencies = np.bincount(sums, minlength=13)

    print("\nDice sum frequencies:")
    for total in range(2, 13):
        print(
            f"Sum {total}: {frequencies[total]}, "
            f"probability={frequencies[total] / trials:.4f}"
        )


if __name__ == "__main__":
    main()
