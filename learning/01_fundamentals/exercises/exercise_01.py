import numpy as np


def main() -> None:
    print("=" * 60)
    print("EXERCISE 01: LIST VS NUMPY ARRAY")
    print("=" * 60)

    # --------------------------------
    # PART 1: PYTHON LIST OPERATIONS
    # --------------------------------

    sales_week_1 = [100, 200, 300, 400]
    sales_week_2 = [50, 60, 70, 80]

    # List addition means concatenation.
    list_addition = sales_week_1 + sales_week_2

    # List multiplication means repetition.
    list_multiplication = sales_week_1 * 2

    print("\nPYTHON LIST RESULTS")
    print("List addition:", list_addition)
    print("List multiplication:", list_multiplication)

    # --------------------------------
    # PART 2: NUMPY ARRAY OPERATIONS
    # --------------------------------

    array_week_1 = np.array(sales_week_1)
    array_week_2 = np.array(sales_week_2)

    # Element-wise addition.
    array_addition = array_week_1 + array_week_2

    # Element-wise multiplication.
    array_multiplication = array_week_1 * 2

    # Explicit array concatenation.
    array_concatenation = np.concatenate((array_week_1, array_week_2))

    print("\nNUMPY ARRAY RESULTS")
    print("Element-wise addition:", array_addition)
    print("Element-wise multiplication:", array_multiplication)
    print("Array concatenation:", array_concatenation)

    print("\nEXPERIMENT COMPLETED!")


if __name__ == "__main__":
    main()
