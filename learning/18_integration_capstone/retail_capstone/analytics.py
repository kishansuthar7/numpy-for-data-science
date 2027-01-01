"""Analytics engine for the Retail Sales Intelligence capstone."""

from __future__ import annotations

from pathlib import Path

import numpy as np

PRODUCT_NAMES = (
    "Product A",
    "Product B",
    "Product C",
    "Product D",
)

PRODUCT_PRICES = np.array(
    [100.0, 150.0, 80.0, 200.0],
    dtype=np.float64,
)

PRODUCT_CATEGORY_IDS = np.array([0, 0, 1, 1], dtype=np.int64)

CATEGORY_NAMES = ("Essentials", "Specialty")
WEEKDAY_NAMES = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
)


def load_and_clean_sales_data(csv_path: str | Path) -> dict:
    """Load, validate and impute missing values from a retail CSV."""

    path = Path(csv_path)

    if not path.is_file():
        raise FileNotFoundError(f"Sales dataset not found: {path}")

    header = path.read_text(encoding="utf-8").splitlines()[0].strip()

    expected_header = (
        "date,product_a_units,product_b_units,product_c_units,product_d_units"
    )

    if header != expected_header:
        raise ValueError("Dataset columns do not match the expected schema.")

    date_text = np.genfromtxt(
        path,
        delimiter=",",
        skip_header=1,
        usecols=0,
        dtype=str,
    )

    if date_text.ndim != 1 or date_text.size < 14:
        raise ValueError("Dataset must contain at least 14 daily records.")

    try:
        dates = date_text.astype("datetime64[D]")
    except (TypeError, ValueError) as exc:
        raise ValueError("Dataset contains invalid dates.") from exc

    if np.isnat(dates).any():
        raise ValueError("Dataset contains invalid or missing dates.")

    if np.unique(dates).size != dates.size:
        raise ValueError("Dataset contains duplicate dates.")

    if np.any(np.diff(dates.astype(np.int64)) <= 0):
        raise ValueError("Dates must be strictly increasing.")

    daily_dates = dates.astype("datetime64[D]")
    expected_dates = daily_dates[0] + np.arange(dates.size).astype("timedelta64[D]")
    if not np.array_equal(daily_dates, expected_dates):
        raise ValueError(
            "Dates must contain one consecutive daily record per calendar day."
        )

    raw_sales = np.genfromtxt(
        path,
        delimiter=",",
        skip_header=1,
        usecols=(1, 2, 3, 4),
        dtype=np.float64,
        missing_values="",
        filling_values=np.nan,
        ndmin=2,
    )

    if raw_sales.shape != (dates.size, len(PRODUCT_NAMES)):
        raise ValueError("Sales matrix has an unexpected shape.")

    if np.isinf(raw_sales).any():
        raise ValueError("Sales data cannot contain infinite values.")

    observed_mask = ~np.isnan(raw_sales)

    if np.any(raw_sales[observed_mask] < 0):
        raise ValueError("Observed sales cannot be negative.")
    if np.any(raw_sales[observed_mask] != np.floor(raw_sales[observed_mask])):
        raise ValueError("Observed sales counts must be whole numbers.")

    missing_mask = np.isnan(raw_sales)
    missing_counts = missing_mask.sum(axis=0)

    if np.any(missing_counts == dates.size):
        raise ValueError("A product column contains only missing values.")

    product_means = np.nanmean(raw_sales, axis=0)

    cleaned_sales = np.where(
        missing_mask,
        product_means[np.newaxis, :],
        raw_sales,
    )

    if not np.isfinite(cleaned_sales).all():
        raise ValueError("Cleaning produced non-finite sales values.")

    return {
        "dates": dates,
        "raw_sales": raw_sales,
        "sales": cleaned_sales,
        "missing_mask": missing_mask,
        "missing_counts": missing_counts,
        "product_means": product_means,
    }


def analyze_sales(data: dict) -> dict:
    """Calculate retail sales metrics, trends and baseline forecasts."""

    dates = np.asarray(data["dates"])
    sales = np.asarray(data["sales"], dtype=np.float64)
    missing_counts = np.asarray(data["missing_counts"], dtype=np.int64)

    if dates.ndim != 1 or sales.ndim != 2:
        raise ValueError("Dates and sales must be one- and two-dimensional.")

    if sales.shape != (dates.size, len(PRODUCT_NAMES)):
        raise ValueError("Sales dimensions do not match the product schema.")

    if dates.size < 14:
        raise ValueError("At least 14 observations are required.")

    if np.isnat(dates).any():
        raise ValueError("Dates cannot contain NaT.")

    if np.any(np.diff(dates.astype(np.int64)) <= 0):
        raise ValueError("Dates must be strictly increasing.")

    daily_dates = dates.astype("datetime64[D]")
    expected_dates = daily_dates[0] + np.arange(dates.size).astype("timedelta64[D]")
    if not np.array_equal(daily_dates, expected_dates):
        raise ValueError(
            "Dates must contain one consecutive daily record per calendar day."
        )

    if not np.isfinite(sales).all() or np.any(sales < 0):
        raise ValueError("Cleaned sales must be finite and non-negative.")

    if missing_counts.shape != (len(PRODUCT_NAMES),):
        raise ValueError("Missing-value counts have an invalid shape.")

    # Total units by product and by day.
    product_units = sales.sum(axis=0)
    daily_units = sales.sum(axis=1)

    # Revenue calculation using broadcasting and einsum.
    product_revenue = product_units * PRODUCT_PRICES

    daily_revenue = np.einsum(
        "dp,p->d",
        sales,
        PRODUCT_PRICES,
        optimize=True,
    )

    total_revenue = float(daily_revenue.sum())

    # Aggregate products into two categories.
    category_units = np.zeros(len(CATEGORY_NAMES), dtype=np.float64)

    np.add.at(
        category_units,
        PRODUCT_CATEGORY_IDS,
        product_units,
    )

    category_revenue = np.zeros(len(CATEGORY_NAMES), dtype=np.float64)

    np.add.at(
        category_revenue,
        PRODUCT_CATEGORY_IDS,
        product_revenue,
    )

    # Seven-day rolling averages.
    rolling_windows = np.lib.stride_tricks.sliding_window_view(
        sales,
        window_shape=7,
        axis=0,
    )

    rolling_7d_sales = rolling_windows.mean(axis=-1)

    rolling_7d_revenue = np.lib.stride_tricks.sliding_window_view(
        daily_revenue,
        window_shape=7,
    ).mean(axis=-1)

    # Day-of-week revenue aggregation.
    # 1970-01-01 was Thursday, represented by index 3.
    weekday_indices = (dates.astype("datetime64[D]").astype(np.int64) + 3) % 7

    weekday_revenue = np.zeros(7, dtype=np.float64)
    weekday_counts = np.zeros(7, dtype=np.int64)

    np.add.at(weekday_revenue, weekday_indices, daily_revenue)
    np.add.at(weekday_counts, weekday_indices, 1)

    weekday_average_revenue = np.divide(
        weekday_revenue,
        weekday_counts,
        out=np.zeros_like(weekday_revenue),
        where=weekday_counts > 0,
    )

    # Product correlations.
    correlation_matrix = np.corrcoef(sales, rowvar=False)

    if not np.isfinite(correlation_matrix).all():
        raise ValueError("Correlation matrix contains invalid values.")

    # Top-selling products.
    top_product_indices = np.argsort(product_units)[::-1][:3]

    # Fit a linear trend using least squares.
    time_index = np.arange(dates.size, dtype=np.float64)
    centered_time = time_index - time_index.mean()

    design_matrix = np.column_stack(
        (
            np.ones(dates.size),
            centered_time,
        )
    )

    trend_coefficients, _, _, _ = np.linalg.lstsq(
        design_matrix,
        daily_revenue,
        rcond=None,
    )

    fitted_revenue = design_matrix @ trend_coefficients

    residual_rmse = float(np.sqrt(np.mean((daily_revenue - fitted_revenue) ** 2)))

    # Seven-day linear baseline forecast.
    future_index = np.arange(
        dates.size,
        dates.size + 7,
        dtype=np.float64,
    )

    future_centered_time = future_index - time_index.mean()

    forecast_design = np.column_stack(
        (
            np.ones(7),
            future_centered_time,
        )
    )

    forecast_revenue = np.maximum(
        forecast_design @ trend_coefficients,
        0.0,
    )

    forecast_dates = dates[-1] + np.arange(1, 8).astype("timedelta64[D]")

    return {
        "dates": dates,
        "sales": sales,
        "missing_counts": missing_counts,
        "product_means": np.asarray(data["product_means"]),
        "product_units": product_units,
        "daily_units": daily_units,
        "product_revenue": product_revenue,
        "daily_revenue": daily_revenue,
        "total_revenue": np.array(total_revenue),
        "category_units": category_units,
        "category_revenue": category_revenue,
        "rolling_7d_sales": rolling_7d_sales,
        "rolling_7d_revenue": rolling_7d_revenue,
        "weekday_revenue": weekday_revenue,
        "weekday_counts": weekday_counts,
        "weekday_average_revenue": weekday_average_revenue,
        "correlation_matrix": correlation_matrix,
        "top_product_indices": top_product_indices,
        "trend_coefficients": trend_coefficients,
        "fitted_revenue": fitted_revenue,
        "trend_rmse": np.array(residual_rmse),
        "forecast_dates": forecast_dates,
        "forecast_revenue": forecast_revenue,
    }


def save_report(report: dict, output_path: str | Path) -> Path:
    """Save analytical results in a compressed NPZ file."""

    required_keys = (
        "dates",
        "sales",
        "product_units",
        "daily_revenue",
        "forecast_dates",
        "forecast_revenue",
    )

    missing_keys = [key for key in required_keys if key not in report]

    if missing_keys:
        raise ValueError(f"Report is missing required keys: {missing_keys}")

    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)

    np.savez_compressed(destination, **report)

    return destination
