"""Run the complete Retail Sales Intelligence capstone."""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from retail_capstone.analytics import (
    CATEGORY_NAMES,
    PRODUCT_NAMES,
    WEEKDAY_NAMES,
    analyze_sales,
    load_and_clean_sales_data,
    save_report,
)
from retail_capstone.data_generation import generate_sales_data

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "daily_sales.csv"
OUTPUT_PATH = ROOT / "outputs" / "retail_analysis_report.npz"


def print_report(report: dict) -> None:
    """Print the business analysis in a readable format."""

    print("\n" + "=" * 65)
    print("RETAIL SALES INTELLIGENCE REPORT")
    print("=" * 65)

    print("\nDATASET SUMMARY")
    print("Observation count:", report["sales"].shape[0])
    print("Product count:", report["sales"].shape[1])
    print("Missing observations:", int(report["missing_counts"].sum()))
    print("\nESTIMATION NOTE")
    print(
        "Sales and revenue metrics below include product-column mean-imputed "
        "values. Treat them as estimates, not fully observed transaction totals."
    )

    print("\nPRODUCT PERFORMANCE (ESTIMATES INCLUDING IMPUTATION)")

    for index, name in enumerate(PRODUCT_NAMES):
        print(
            f"{name}: "
            f"Estimated units: {report['product_units'][index]:.2f} | "
            f"Estimated revenue: {report['product_revenue'][index]:.2f} | "
            f"Imputed values: {report['missing_counts'][index]}"
        )

    print("\nCATEGORY PERFORMANCE (ESTIMATED)")

    for index, name in enumerate(CATEGORY_NAMES):
        print(
            f"{name}: "
            f"Estimated units: {report['category_units'][index]:.2f} | "
            f"Estimated revenue: {report['category_revenue'][index]:.2f}"
        )

    print("\nBUSINESS SUMMARY")
    print(
        "Estimated total units (including imputation):",
        round(float(report["daily_units"].sum()), 2),
    )
    print(
        "Estimated total revenue (including imputation):",
        round(float(report["total_revenue"]), 2),
    )

    top_indices = report["top_product_indices"]

    print("\nTOP THREE PRODUCTS BY ESTIMATED UNITS")

    for rank, index in enumerate(top_indices, start=1):
        print(
            f"{rank}. {PRODUCT_NAMES[index]}: "
            f"Estimated units: {report['product_units'][index]:.2f}"
        )

    print("\nWEEKDAY REVENUE (ESTIMATED)")

    for index, name in enumerate(WEEKDAY_NAMES):
        print(
            f"{name}: "
            f"Total={report['weekday_revenue'][index]:.2f}, "
            f"Days={report['weekday_counts'][index]}, "
            f"Average={report['weekday_average_revenue'][index]:.2f}"
        )

    print("\nTREND MODEL")
    print("Intercept:", round(float(report["trend_coefficients"][0]), 4))
    print("Daily slope:", round(float(report["trend_coefficients"][1]), 4))
    print("In-sample RMSE:", round(float(report["trend_rmse"]), 4))

    print("\nNEXT SEVEN DAYS: BASELINE REVENUE FORECAST (ESTIMATED)")

    for date, revenue in zip(
        report["forecast_dates"],
        report["forecast_revenue"],
        strict=True,
    ):
        print(f"{date}: {revenue:.2f}")

    print("\nMODEL LIMITATION")
    print(
        "This is a simple linear baseline. It does not explicitly "
        "model weekday seasonality or future events."
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Retail Sales Intelligence NumPy Capstone"
    )

    parser.add_argument(
        "--regenerate",
        action="store_true",
        help="Regenerate the deterministic input dataset.",
    )

    args = parser.parse_args()

    print("Starting Retail Sales Intelligence pipeline...")

    if args.regenerate or not DATA_PATH.exists():
        print("Generating synthetic retail dataset...")

        generate_sales_data(
            output_path=DATA_PATH,
            days=90,
            seed=2026,
        )
    else:
        print("Using existing dataset:", DATA_PATH)

    print("Loading and validating dataset...")

    data = load_and_clean_sales_data(DATA_PATH)

    print("Dataset shape:", data["sales"].shape)
    print("Missing values before cleaning:", int(data["missing_mask"].sum()))
    print("Cleaning completed successfully.")

    print("Running sales analytics...")

    report = analyze_sales(data)

    print_report(report)

    print("\nSaving compressed analytical report...")

    saved_path = save_report(report, OUTPUT_PATH)

    # Verify that the report can be reopened.
    with np.load(saved_path, allow_pickle=False) as saved_report:
        print("Saved report keys:", len(saved_report.files))
        print("Saved sales shape:", saved_report["sales"].shape)
        print("Saved forecast shape:", saved_report["forecast_revenue"].shape)

    print("\nReport saved at:", saved_path)
    print("\nCAPSTONE PIPELINE COMPLETED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
