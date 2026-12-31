"""Exercise 05: Partial sorting and top-k selection."""

import numpy as np


def main():
    scores = np.array([2.4, 5.1, 3.3, 8.2, 6.4, 9.1, 4.8])
    k = 3

    candidate_indices = np.argpartition(scores, -k)[-k:]
    ordering = np.argsort(scores[candidate_indices])[::-1]

    top_indices = candidate_indices[ordering]

    print("All scores:", scores)
    print("Top-k indices:", top_indices)
    print("Top-k scores:", scores[top_indices])


if __name__ == "__main__":
    main()
