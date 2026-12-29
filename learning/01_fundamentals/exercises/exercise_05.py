import numpy as np


def main() -> None:
    print("=" * 75)
    print("EXERCISE 05: PRODUCT REVENUE ANALYTICS")
    print("=" * 75)

    # --------------------------------
    # PART 1: DATASET
    # --------------------------------

    product_names = [
        "Notebook",
        "Backpack",
        "Pen Pack",
        "Calculator",
        "Mouse",
        "Keyboard",
        "Monitor",
        "USB Drive",
    ]

    units_sold = [10, 5, 12, 4, 8, 6, 3, 15]

    price_per_unit = [50, 450, 30, 250, 350, 800, 7500, 400]

    # --------------------------------
    # PART 2: PYTHON LIST CALCULATION
    # --------------------------------

    python_revenue = [
        units * price for units, price in zip(units_sold, price_per_unit, strict=True)
    ]

    # --------------------------------
    # PART 3: NUMPY ARRAY CALCULATION
    # --------------------------------

    units_array = np.array(units_sold, dtype=np.int64)

    price_array = np.array(price_per_unit, dtype=np.float64)

    numpy_revenue = units_array * price_array

    # --------------------------------
    # PART 4: DISPLAY RESULTS
    # --------------------------------

    print("\nPRODUCT REVENUE REPORT")
    print("-" * 75)

    print(f"{'Product':<15}{'Units':>8}{'Price':>12}{'Revenue':>15}")

    print("-" * 75)

    for name, units, price, revenue in zip(
        product_names, units_array, price_array, numpy_revenue, strict=True
    ):
        print(f"{name:<15}{units:>8}{price:>12.2f}{revenue:>15.2f}")

    # --------------------------------
    # PART 5: ANALYTICS
    # --------------------------------

    total_revenue = np.sum(numpy_revenue)

    average_revenue = np.mean(numpy_revenue)

    highest_revenue_index = np.argmax(numpy_revenue)

    lowest_revenue_index = np.argmin(numpy_revenue)

    # --------------------------------
    # PART 6: VALIDATION
    # --------------------------------

    assert np.allclose(python_revenue, numpy_revenue)

    # --------------------------------
    # PART 7: FINAL REPORT
    # --------------------------------

    print("\nBUSINESS ANALYTICS")
    print("-" * 75)

    print(f"Total revenue: {total_revenue:.2f}")
    print(f"Average revenue: {average_revenue:.2f}")

    print("Highest revenue product:", product_names[highest_revenue_index])

    print("Highest revenue:", numpy_revenue[highest_revenue_index])

    print("Lowest revenue product:", product_names[lowest_revenue_index])

    print("Lowest revenue:", numpy_revenue[lowest_revenue_index])

    print("\nVALIDATION")
    print("Python and NumPy results match!")

    print("\nEXPERIMENT COMPLETED!")


if __name__ == "__main__":
    main()
