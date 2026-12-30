"""Exercise 05: Empirical Probability with Coin Tosses and Dice."""

import numpy as np


def main() -> None:
    rng = np.random.default_rng(seed=42)
    trials = 100_000

    print("EXERCISE 05: EMPIRICAL PROBABILITY")
    print("-" * 50)

    coin_flips = rng.integers(0, 2, size=trials)
    heads_count = np.sum(coin_flips == 1)
    tails_count = np.sum(coin_flips == 0)

    print("\nCOIN TOSS")
    print("Total trials:", trials)
    print("Heads count:", heads_count)
    print("Tails count:", tails_count)
    print(f"Estimated P(Heads): {heads_count / trials:.4f}")
    print(f"Theoretical P(Heads): {0.5:.4f}")

    die_rolls = rng.integers(1, 7, size=trials)
    six_count = np.sum(die_rolls == 6)

    print("\nSINGLE DIE")
    print("Number of sixes:", six_count)
    print(f"Estimated P(Six): {six_count / trials:.4f}")
    print(f"Theoretical P(Six): {1 / 6:.4f}")

    print("\nDIE FREQUENCIES")
    for face in range(1, 7):
        count = np.sum(die_rolls == face)
        print(f"Face {face}: {count}, probability={count / trials:.4f}")


if __name__ == "__main__":
    main()
