"""Exercise 03: Shuffling and Permutation."""

import numpy as np


def main() -> None:
    rng = np.random.default_rng(seed=42)

    products = np.array(["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"])

    print("EXERCISE 03: SHUFFLING AND PERMUTATION")
    print("-" * 50)

    original = products.copy()
    shuffled = products.copy()

    rng.shuffle(shuffled)
    permuted = rng.permutation(products)

    print("Original array:", original)
    print("After shuffle:", shuffled)
    print("After permutation:", permuted)

    print("\nOriginal remains unchanged:", np.array_equal(products, original))
    print(
        "Shuffled contains same items:",
        np.array_equal(np.sort(shuffled), np.sort(original)),
    )
    print(
        "Permutation contains same items:",
        np.array_equal(np.sort(permuted), np.sort(original)),
    )

    numbers = np.arange(1, 11)
    random_order = rng.permutation(numbers)

    print("\nOriginal numbers:", numbers)
    print("Random order:", random_order)


if __name__ == "__main__":
    main()
