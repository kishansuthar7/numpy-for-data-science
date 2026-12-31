from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
MODULE_ROOT = REPOSITORY_ROOT / "learning" / "15_fourier_transform_and_signal_analysis"
EXAMPLE_PATH = MODULE_ROOT / "examples" / "01_fourier_transform_and_signal_analysis.py"

SCRIPT_CASES = [
    pytest.param(
        EXAMPLE_PATH,
        "FOURIER TRANSFORM ANALYSIS COMPLETED",
        id="main-warehouse-signal-analysis",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_01.py",
        "Sampling fundamentals completed",
        id="exercise-01-sampling",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_02.py",
        "Full FFT computation completed",
        id="exercise-02-full-fft",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_03.py",
        "One-sided amplitude spectrum completed",
        id="exercise-03-rfft",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_04.py",
        "Inverse FFT reconstruction completed",
        id="exercise-04-inverse",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_05.py",
        "Phase spectrum analysis completed",
        id="exercise-05-phase",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_06.py",
        "Windowing and leakage analysis completed",
        id="exercise-06-windowing",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_07.py",
        "FFT filtering completed",
        id="exercise-07-filtering",
    ),
    pytest.param(
        MODULE_ROOT / "exercises" / "exercise_08.py",
        "Sensor FFT pipeline completed",
        id="exercise-08-integrated-pipeline",
    ),
]


@pytest.mark.parametrize(("script_path", "expected_output"), SCRIPT_CASES)
def test_module_15_script_runs_and_reports_expected_result(
    script_path: Path,
    expected_output: str,
) -> None:
    """Smoke-test every Module 15 script in a separate Python process."""
    result = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=REPOSITORY_ROOT,
        capture_output=True,
        text=True,
        check=False,
        timeout=60,
    )
    assert result.returncode == 0, (
        f"Script failed: {script_path.name}\n"
        f"STDOUT:\n{result.stdout}\n"
        f"STDERR:\n{result.stderr}"
    )
    assert expected_output in result.stdout


def load_example_module():
    spec = importlib.util.spec_from_file_location(
        "module_15_example",
        EXAMPLE_PATH,
    )
    assert spec is not None
    assert spec.loader is not None

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_single_sided_amplitude_recovers_known_sinusoid() -> None:
    module = load_example_module()
    sampling_rate = 128.0
    sample_count = 512
    time = np.arange(sample_count) / sampling_rate
    signal = 2.5 * np.sin(2 * np.pi * 8.0 * time)

    frequencies, amplitudes = module.single_sided_amplitude(
        signal,
        sampling_rate,
    )
    peak_index = int(np.argmax(amplitudes[1:]) + 1)

    assert frequencies[peak_index] == pytest.approx(8.0)
    assert amplitudes[peak_index] == pytest.approx(2.5, abs=1e-12)
    reconstructed = np.fft.irfft(
        np.fft.rfft(signal),
        n=sample_count,
    )
    assert np.allclose(reconstructed, signal)


def test_lowpass_filter_removes_high_frequency_component() -> None:
    module = load_example_module()
    sampling_rate = 128.0
    sample_count = 512
    time = np.arange(sample_count) / sampling_rate
    useful = np.sin(2 * np.pi * 5.0 * time)
    observed = useful + 0.5 * np.sin(2 * np.pi * 35.0 * time)

    filtered = module.lowpass_filter(observed, sampling_rate, 10.0)

    assert np.sqrt(np.mean((filtered - useful) ** 2)) < 1e-10
    assert filtered.shape == observed.shape


def test_signal_validation_rejects_invalid_inputs() -> None:
    module = load_example_module()

    with pytest.raises(ValueError):
        module.validate_signal(np.array([[1.0, 2.0]]), 100.0)
    with pytest.raises(ValueError):
        module.validate_signal(np.array([1.0, np.nan]), 100.0)
    with pytest.raises(ValueError):
        module.validate_signal(np.array([1.0, 2.0]), 0.0)
    with pytest.raises(ValueError):
        module.lowpass_filter(np.array([1.0, 2.0]), 100.0, 60.0)
