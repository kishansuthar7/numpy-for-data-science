"""Automated tests for the NumPy Integration Capstone."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
MODULE_ROOT = ROOT / "learning" / "18_integration_capstone"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)

    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load module: {path}")

    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)

    return module


GENERATOR = load_module(
    "capstone_data_generation",
    MODULE_ROOT / "retail_capstone" / "data_generation.py",
)

ANALYTICS = load_module(
    "capstone_analytics",
    MODULE_ROOT / "retail_capstone" / "analytics.py",
)


@pytest.fixture
def generated_dataset(tmp_path):
    return GENERATOR.generate_sales_data(
        tmp_path / "daily_sales.csv",
        days=90,
        seed=2026,
    )


@pytest.fixture
def cleaned_data(generated_dataset):
    return ANALYTICS.load_and_clean_sales_data(generated_dataset)


@pytest.fixture
def report(cleaned_data):
    return ANALYTICS.analyze_sales(cleaned_data)


def test_generator_creates_expected_shape_and_missing_values(
    generated_dataset,
):
    raw = np.genfromtxt(
        generated_dataset,
        delimiter=",",
        skip_header=1,
        usecols=(1, 2, 3, 4),
        dtype=np.float64,
        missing_values="",
        filling_values=np.nan,
        ndmin=2,
    )

    assert raw.shape == (90, 4)
    assert int(np.isnan(raw).sum()) == 6
    assert np.all(raw[~np.isnan(raw)] >= 0)


def test_generator_is_deterministic(tmp_path):
    first = GENERATOR.generate_sales_data(
        tmp_path / "first.csv",
        days=90,
        seed=123,
    )

    second = GENERATOR.generate_sales_data(
        tmp_path / "second.csv",
        days=90,
        seed=123,
    )

    assert first.read_text(encoding="utf-8") == (second.read_text(encoding="utf-8"))


def test_generator_rejects_too_few_days(tmp_path):
    with pytest.raises(ValueError, match="at least 14"):
        GENERATOR.generate_sales_data(
            tmp_path / "invalid.csv",
            days=10,
        )


def test_generator_rejects_boolean_days(tmp_path):
    with pytest.raises(ValueError, match="integer"):
        GENERATOR.generate_sales_data(
            tmp_path / "invalid.csv",
            days=True,
        )


def test_generator_rejects_boolean_seed(tmp_path):
    with pytest.raises(ValueError, match="seed must be an integer"):
        GENERATOR.generate_sales_data(
            tmp_path / "invalid.csv",
            seed=True,
        )


def test_loader_imputes_product_column_means(cleaned_data):
    raw = cleaned_data["raw_sales"]
    cleaned = cleaned_data["sales"]

    assert np.isnan(raw).sum() == 6
    assert np.isfinite(cleaned).all()

    expected_means = np.nanmean(raw, axis=0)

    np.testing.assert_allclose(
        cleaned_data["product_means"],
        expected_means,
    )

    for column in range(4):
        missing_rows = np.isnan(raw[:, column])

        np.testing.assert_allclose(
            cleaned[missing_rows, column],
            expected_means[column],
        )


def test_loader_preserves_original_missing_counts(cleaned_data):
    np.testing.assert_array_equal(
        cleaned_data["missing_counts"],
        [2, 2, 1, 1],
    )


def test_loader_rejects_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        ANALYTICS.load_and_clean_sales_data(tmp_path / "missing.csv")


def test_loader_rejects_invalid_header(generated_dataset):
    lines = generated_dataset.read_text(encoding="utf-8").splitlines()
    lines[0] = "date,wrong_a,wrong_b,wrong_c,wrong_d"

    generated_dataset.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="expected schema"):
        ANALYTICS.load_and_clean_sales_data(generated_dataset)


def test_loader_rejects_invalid_dates(generated_dataset):
    lines = generated_dataset.read_text(encoding="utf-8").splitlines()
    columns = lines[1].split(",")
    columns[0] = "not-a-date"
    lines[1] = ",".join(columns)

    generated_dataset.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="invalid dates"):
        ANALYTICS.load_and_clean_sales_data(generated_dataset)


def test_loader_rejects_duplicate_dates(generated_dataset):
    lines = generated_dataset.read_text(encoding="utf-8").splitlines()
    lines[2] = lines[1]

    generated_dataset.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="duplicate dates"):
        ANALYTICS.load_and_clean_sales_data(generated_dataset)


def test_loader_rejects_non_chronological_dates(generated_dataset):
    lines = generated_dataset.read_text(encoding="utf-8").splitlines()
    lines[1], lines[2] = lines[2], lines[1]

    generated_dataset.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="strictly increasing"):
        ANALYTICS.load_and_clean_sales_data(generated_dataset)


def test_loader_rejects_missing_calendar_day(generated_dataset):
    lines = generated_dataset.read_text(encoding="utf-8").splitlines()
    del lines[30]
    generated_dataset.write_text("\n".join(lines) + "\n", encoding="utf-8")

    with pytest.raises(ValueError, match="consecutive daily record"):
        ANALYTICS.load_and_clean_sales_data(generated_dataset)


def test_analyze_sales_rejects_non_consecutive_dates(cleaned_data):
    data = dict(cleaned_data)
    dates = cleaned_data["dates"].copy()
    dates[1:] += np.timedelta64(1, "D")
    data["dates"] = dates

    with pytest.raises(ValueError, match="consecutive daily record"):
        ANALYTICS.analyze_sales(data)


def test_loader_rejects_fractional_sales(generated_dataset):
    lines = generated_dataset.read_text(encoding="utf-8").splitlines()
    columns = lines[1].split(",")
    columns[1] = "12.5"
    lines[1] = ",".join(columns)

    generated_dataset.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="whole numbers"):
        ANALYTICS.load_and_clean_sales_data(generated_dataset)


def test_loader_rejects_negative_sales(generated_dataset):
    lines = generated_dataset.read_text(encoding="utf-8").splitlines()
    columns = lines[1].split(",")
    columns[1] = "-5"
    lines[1] = ",".join(columns)

    generated_dataset.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="cannot be negative"):
        ANALYTICS.load_and_clean_sales_data(generated_dataset)


def test_loader_rejects_infinite_sales(generated_dataset):
    lines = generated_dataset.read_text(encoding="utf-8").splitlines()
    columns = lines[1].split(",")
    columns[1] = "inf"
    lines[1] = ",".join(columns)

    generated_dataset.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="infinite"):
        ANALYTICS.load_and_clean_sales_data(generated_dataset)


def test_loader_rejects_all_missing_product_column(generated_dataset):
    lines = generated_dataset.read_text(encoding="utf-8").splitlines()

    for index in range(1, len(lines)):
        columns = lines[index].split(",")
        columns[1] = ""
        lines[index] = ",".join(columns)

    generated_dataset.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="only missing values"):
        ANALYTICS.load_and_clean_sales_data(generated_dataset)


def test_analytics_returns_expected_array_shapes(report):
    assert report["sales"].shape == (90, 4)
    assert report["daily_units"].shape == (90,)
    assert report["daily_revenue"].shape == (90,)
    assert report["product_units"].shape == (4,)
    assert report["product_revenue"].shape == (4,)
    assert report["category_units"].shape == (2,)
    assert report["rolling_7d_sales"].shape == (84, 4)
    assert report["rolling_7d_revenue"].shape == (84,)
    assert report["correlation_matrix"].shape == (4, 4)
    assert report["forecast_revenue"].shape == (7,)


def test_total_revenue_matches_product_revenue(report):
    expected = report["product_units"] @ ANALYTICS.PRODUCT_PRICES

    assert float(report["total_revenue"]) == pytest.approx(float(expected))

    assert report["daily_revenue"].sum() == pytest.approx(expected)


def test_category_aggregation_matches_product_mapping(report):
    expected_units = np.array(
        [
            report["product_units"][:2].sum(),
            report["product_units"][2:].sum(),
        ]
    )

    expected_revenue = np.array(
        [
            report["product_revenue"][:2].sum(),
            report["product_revenue"][2:].sum(),
        ]
    )

    np.testing.assert_allclose(report["category_units"], expected_units)
    np.testing.assert_allclose(
        report["category_revenue"],
        expected_revenue,
    )


def test_rolling_averages_match_direct_computation(report):
    sales = report["sales"]

    expected = np.array(
        [sales[index : index + 7].mean(axis=0) for index in range(sales.shape[0] - 6)]
    )

    np.testing.assert_allclose(report["rolling_7d_sales"], expected)


def test_weekday_counts_and_revenue_are_complete(report):
    assert report["weekday_counts"].sum() == 90

    assert report["weekday_revenue"].sum() == pytest.approx(
        report["daily_revenue"].sum()
    )

    assert np.isfinite(report["weekday_average_revenue"]).all()


def test_correlation_matrix_is_symmetric(report):
    correlation = report["correlation_matrix"]

    np.testing.assert_allclose(correlation, correlation.T)
    np.testing.assert_allclose(np.diag(correlation), np.ones(4))


def test_forecast_dates_follow_last_observed_date(report):
    expected_dates = report["dates"][-1] + np.arange(1, 8).astype("timedelta64[D]")

    np.testing.assert_array_equal(
        report["forecast_dates"],
        expected_dates,
    )


def test_forecast_is_finite_and_non_negative(report):
    forecast = report["forecast_revenue"]

    assert np.isfinite(forecast).all()
    assert np.all(forecast >= 0)


def test_top_products_are_in_descending_order(report):
    indices = report["top_product_indices"]
    selected_units = report["product_units"][indices]

    assert indices.shape == (3,)
    assert np.all(np.diff(selected_units) <= 0)


def test_report_can_be_saved_and_reloaded(report, tmp_path):
    output = ANALYTICS.save_report(
        report,
        tmp_path / "analysis.npz",
    )

    assert output.is_file()

    with np.load(output, allow_pickle=False) as saved:
        np.testing.assert_allclose(
            saved["product_units"],
            report["product_units"],
        )

        np.testing.assert_allclose(
            saved["daily_revenue"],
            report["daily_revenue"],
        )

        np.testing.assert_allclose(
            saved["forecast_revenue"],
            report["forecast_revenue"],
        )


def test_save_report_rejects_missing_required_keys(tmp_path):
    with pytest.raises(ValueError, match="required keys"):
        ANALYTICS.save_report(
            {"dates": np.array(["2026-01-01"], dtype="datetime64[D]")},
            tmp_path / "invalid.npz",
        )


def test_capstone_python_files_compile():
    paths = [
        MODULE_ROOT / "run_capstone.py",
        MODULE_ROOT / "retail_capstone" / "__init__.py",
        MODULE_ROOT / "retail_capstone" / "data_generation.py",
        MODULE_ROOT / "retail_capstone" / "analytics.py",
    ]

    assert all(path.is_file() for path in paths)

    for path in paths:
        compile(
            path.read_text(encoding="utf-8"),
            str(path),
            "exec",
        )
