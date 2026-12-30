"""Exercise 06: Solving Systems of Linear Equations."""

import numpy as np


def main() -> None:
    coefficients = np.array(
        [
            [2, 1],
            [1, 3],
        ],
        dtype=np.float64,
    )

    constants = np.array([8, 13], dtype=np.float64)

    print("EXERCISE 06: SOLVING LINEAR EQUATIONS")
    print("-" * 50)

    print("Equation system:")
    print("2x + y = 8")
    print("x + 3y = 13")

    solution = np.linalg.solve(coefficients, constants)

    x, y = solution

    print("\nSolution:")
    print("x =", x)
    print("y =", y)

    verification = coefficients @ solution

    print("\nVerification:", verification)
    print("Original constants:", constants)
    print("Solution is correct:", np.allclose(verification, constants))

    # Multiple right-hand sides.
    multiple_constants = np.array(
        [
            [8, 4],
            [13, 7],
        ],
        dtype=np.float64,
    )

    multiple_solutions = np.linalg.solve(
        coefficients,
        multiple_constants,
    )

    print("\nMultiple right-hand sides:")
    print("Constants shape:", multiple_constants.shape)
    print("Solutions:\n", multiple_solutions)


if __name__ == "__main__":
    main()
