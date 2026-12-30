"""Exercise 08: Retail Sales Prediction using Least Squares."""

import numpy as np


def main() -> None:
    advertising_spend = np.array(
        [1, 2, 3, 4, 5, 6],
        dtype=np.float64,
    )

    observed_sales = np.array(
        [5.2, 6.8, 9.1, 10.7, 13.2, 14.9],
        dtype=np.float64,
    )

    # The first feature is the intercept column.
    design_matrix = np.column_stack(
        (
            np.ones(advertising_spend.size),
            advertising_spend,
        )
    )

    print("=" * 60)
    print("       RETAIL SALES PREDICTION: LEAST SQUARES")
    print("=" * 60)

    print("\nREAL-WORLD SCENARIO")
    print("Feature: Advertising spend in thousands of rupees.")
    print("Target: Sales in thousands of rupees.")

    print("\nAdvertising spend:", advertising_spend)
    print("Observed sales:", observed_sales)
    print("Design matrix:\n", design_matrix)
    print("Design matrix shape:", design_matrix.shape)

    coefficients, residuals, rank, singular_values = np.linalg.lstsq(
        design_matrix,
        observed_sales,
        rcond=None,
    )

    intercept, slope = coefficients

    predictions = design_matrix @ coefficients
    errors = observed_sales - predictions

    mse = np.mean(errors**2)
    rmse = np.sqrt(mse)

    ss_res = np.sum(errors**2)
    ss_total = np.sum((observed_sales - np.mean(observed_sales)) ** 2)
    r_squared = 1 - (ss_res / ss_total)

    new_spend = 7.0
    new_prediction = np.array([1.0, new_spend]) @ coefficients

    print("\nMODEL RESULTS")
    print("Intercept:", intercept)
    print("Slope:", slope)
    print("Model equation:")
    print(f"Sales = {intercept:.4f} + {slope:.4f} * Advertising Spend")

    print("\nPREDICTIONS")
    for spend, actual, predicted in zip(
        advertising_spend,
        observed_sales,
        predictions,
        strict=True,
    ):
        print(f"Spend={spend:.1f}, Actual={actual:.2f}, Predicted={predicted:.2f}")

    print("\nMODEL EVALUATION")
    print("Residuals:", errors)
    print("MSE:", mse)
    print("RMSE:", rmse)
    print("R-squared:", r_squared)
    print("Matrix rank:", rank)
    print("Residual sum of squares returned by lstsq:", residuals)

    print(
        f"\nPredicted sales for advertising spend {new_spend:.1f}: "
        f"{new_prediction:.3f} thousand rupees"
    )

    print("\n" + "=" * 60)
    print("PROJECT COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()
