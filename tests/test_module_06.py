"""Regression tests for Module 06 inventory simulation."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np

MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "learning"
    / "06_random_number_generation_and_probability"
    / "examples"
    / "01_random_generation_and_probability.py"
)

module_spec = importlib.util.spec_from_file_location(
    "module_06_random_probability",
    MODULE_PATH,
)

if module_spec is None or module_spec.loader is None:
    raise ImportError(f"Cannot load Module 06: {MODULE_PATH}")

MODULE = importlib.util.module_from_spec(module_spec)
module_spec.loader.exec_module(MODULE)


def test_zero_demand_reports_fill_rate_as_not_applicable(capsys):
    MODULE.simulate_inventory(
        np.random.default_rng(42),
        np.array(["No-demand product"]),
        np.array([0]),
        np.array([10]),
        simulated_days=30,
    )

    output = capsys.readouterr().out

    assert "Fill rate: N/A (no demand)" in output
    assert "Stockout probability: 0.00%" in output
    assert "Availability: 100.00%" in output
    assert "Total units lost: 0" in output


def test_positive_demand_fill_rate_remains_correct(capsys):
    seed = 42
    mean_demand = np.array([5])
    stock = np.array([3])
    simulated_days = 100

    expected_demand = np.random.default_rng(seed).poisson(
        lam=mean_demand[:, np.newaxis],
        size=(1, simulated_days),
    )

    expected_fulfilled = np.minimum(
        expected_demand,
        stock[:, np.newaxis],
    )

    expected_rate = expected_fulfilled.sum() / expected_demand.sum()

    MODULE.simulate_inventory(
        np.random.default_rng(seed),
        np.array(["Test product"]),
        mean_demand,
        stock,
        simulated_days,
    )

    output = capsys.readouterr().out

    assert f"Fill rate: {expected_rate:.2%}" in output
