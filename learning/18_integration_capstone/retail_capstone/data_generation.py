"""Generate reproducible synthetic retail sales data."""

from __future__ import annotations

from pathlib import Path

import numpy as np

PRODUCT_COLUMNS = (
    "product_a_units",
    "product_b_units",
    "product_c_units",
    "product_d_units",
)

START_DATE = np.datetime64("2026-01-01", "D")


def generate_sales_data(
    output_path: str | Path,
    days: int = 90,
    seed: int = 2026,
) -> Path:
    """Generate daily retail sales with reproducible missing observations."""

    if isinstance(days, (bool, np.bool_)) or not isinstance(days, (int, np.integer)):
        raise ValueError("days must be an integer.")

    if days < 14:
        raise ValueError("days must be at least 14.")

    if isinstance(seed, (bool, np.bool_)) or not isinstance(seed, (int, np.integer)):
        raise ValueError("seed must be an integer.")

    rng = np.random.default_rng(int(seed))

    dates = START_DATE + np.arange(days).astype("timedelta64[D]")

    # Monday = 0, Tuesday = 1, ..., Sunday = 6.
    weekdays = (np.arange(days) + 3) % 7

    weekday_multiplier = np.array(
        [1.00, 1.02, 1.00, 1.05, 1.12, 1.25, 1.18],
        dtype=np.float64,
    )

    base_units = np.array(
        [18.0, 12.0, 25.0, 8.0],
        dtype=np.float64,
    )

    trend_weights = np.array(
        [0.30, 0.20, 0.40, 0.10],
        dtype=np.float64,
    )

    trend = np.linspace(0.0, 5.0, days)[:, np.newaxis]

    # Select the correct weekday multiplier for every date.
    daily_multiplier = weekday_multiplier[weekdays, np.newaxis]

    expected_units = daily_multiplier * base_units + trend * trend_weights

    noise = rng.normal(
        loc=0.0,
        scale=2.0,
        size=(days, len(PRODUCT_COLUMNS)),
    )

    sales = np.maximum(
        0,
        np.rint(expected_units + noise),
    ).astype(np.int64)

    # Create deterministic missing observations.
    missing_count = min(6, max(1, days // 15))

    missing_rows = np.unique(
        np.linspace(
            5,
            days - 5,
            num=missing_count,
            dtype=int,
        )
    )

    missing_mask = np.zeros(sales.shape, dtype=bool)

    for index, row in enumerate(missing_rows):
        column = index % len(PRODUCT_COLUMNS)
        missing_mask[row, column] = True

    # Blank cells represent missing observations.
    sales_text = sales.astype(str).astype(object)
    sales_text[missing_mask] = ""

    table = np.column_stack(
        (
            dates.astype(str),
            sales_text,
        )
    )

    header = "date," + ",".join(PRODUCT_COLUMNS)

    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)

    np.savetxt(
        destination,
        table,
        delimiter=",",
        fmt="%s",
        header=header,
        comments="",
    )

    return destination
