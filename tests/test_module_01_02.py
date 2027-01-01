"""Regression tests for NumPy Modules 01 and 02."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)

    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load module: {path}")

    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


MODULE_01 = load_module(
    "module_01_lists_arrays",
    ROOT
    / "learning"
    / "01_fundamentals"
    / "examples"
    / "01_python_lists_vs_numpy_arrays.py",
)

MODULE_02 = load_module(
    "module_02_indexing_slicing",
    ROOT
    / "learning"
    / "02_indexing_and_slicing"
    / "examples"
    / "01_indexing_and_slicing.py",
)


def test_format_bytes_handles_binary_unit_boundaries() -> None:
    assert MODULE_01.format_bytes(0) == "0.00 B"
    assert MODULE_01.format_bytes(1024) == "1.00 KiB"
    assert MODULE_01.format_bytes(1024**2) == "1.00 MiB"
    assert MODULE_01.format_bytes(1024**3) == "1.00 GiB"
    assert MODULE_01.format_bytes(1024**4) == "1.00 TiB"
    assert MODULE_01.format_bytes(1024**5) == "1.00 PiB"


def test_june_sales_classifier_uses_consistent_threshold() -> None:
    sales = np.array([199, 200, 201], dtype=np.int64)

    mask, labels = MODULE_02.classify_june_sales(sales)

    np.testing.assert_array_equal(mask, [False, False, True])
    np.testing.assert_array_equal(
        labels,
        ["Standard", "Standard", "High Performer"],
    )
