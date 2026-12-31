# Module 15: Fourier Transform and Signal Analysis

## Overview

This module introduces Fourier analysis using NumPy's FFT routines.
The practical scenario is vibration monitoring in a warehouse, where a
sensor signal contains useful machine frequencies, interference, and noise.

## Learning Objectives

- Understand sampling rate, sampling interval, and Nyquist frequency.
- Convert time-domain signals to the frequency domain.
- Interpret FFT frequency bins.
- Use full FFT and real-input FFT functions.
- Recover single-sided amplitudes correctly.
- Understand phase and FFT normalization.
- Reconstruct signals with inverse transforms.
- Understand spectral leakage and windowing.
- Apply a basic frequency-domain low-pass filter.
- Perform two-dimensional Fourier transforms.

## Topics Covered

| Topic | NumPy concepts |
|---|---|
| Sampling | Sampling rate, sample spacing, Nyquist |
| Full FFT | fft, ifft, fftfreq |
| Real FFT | rfft, irfft, rfftfreq |
| Spectrum display | fftshift, ifftshift |
| Amplitude and phase | abs, angle, one-sided scaling |
| Normalization | backward, forward, ortho |
| Windowing | hanning, spectral leakage |
| Filtering | Frequency masks, inverse FFT |
| Two-dimensional FFT | fft2, ifft2 |
| Integration | Sensor vibration analysis |

## Project Structure

    15_fourier_transform_and_signal_analysis/
    ├── README.md
    ├── examples/
    │   └── 01_fourier_transform_and_signal_analysis.py
    └── exercises/
        ├── exercise_01.py through exercise_08.py

## Execution

    .\.venv\Scripts\python.exe learning\15_fourier_transform_and_signal_analysis\examples\01_fourier_transform_and_signal_analysis.py

## Important Notes

- The sampling rate is the number of samples collected per second.
- Sample spacing is the reciprocal of the sampling rate.
- Nyquist frequency is half the sampling rate. Frequencies above it cannot
  be uniquely represented without aliasing.
- Frequency resolution for N uniformly spaced samples is sampling_rate / N.
- A full FFT returns positive and negative frequency bins.
- rfft is designed for real-valued input and returns only the non-negative
  half of the spectrum.
- For even N, rfft returns N/2 + 1 values. For odd N, it returns (N+1)/2.
- A one-sided amplitude spectrum doubles positive-frequency amplitudes except
  for DC and, when N is even, the Nyquist bin.
- FFT output is complex. Magnitude is abs(spectrum); phase is angle(spectrum).
- The inverse transform reconstructs the original samples, within numerical
  floating-point tolerance.
- FFT normalization can be backward, forward, or ortho. Matching the same
  normalization in the forward and inverse transforms preserves reconstruction.
- If the signal does not contain an integer number of cycles in the sampled
  window, spectral leakage can spread energy across nearby bins.
- A Hann window reduces sidelobes but also changes amplitude. Its coherent
  gain must be considered when estimating amplitudes.
- Zero padding adds interpolated frequency samples to the displayed spectrum;
  it does not create new information or improve the fundamental resolution.
- An ideal brick-wall frequency mask can cause ringing in the time domain.
- FFT filtering assumes uniformly sampled data. Missing or irregular samples
  should be handled before applying the transform.
- Real signals and measured sensor data often require detrending, windowing,
  calibration, and domain-specific filter design beyond this introduction.
- NumPy FFT promotes float32 inputs to float64 in its standard FFT routines.

## Practical Project

Warehouse Sensor Frequency Analysis:

- Generate a reproducible composite vibration signal.
- Inspect sampling rate and frequency resolution.
- Identify dominant frequency components.
- Calculate amplitude and phase.
- Reconstruct the original signal.
- Compare rectangular and Hann windows.
- Remove high-frequency interference.
- Compare filtered and unfiltered reconstruction error.
- Apply a two-dimensional FFT to a sensor grid.

## Quality Checks

    .\.venv\Scripts\python.exe -m ruff format learning\15_fourier_transform_and_signal_analysis tests\test_module_15.py
    .\.venv\Scripts\python.exe -m ruff check learning\15_fourier_transform_and_signal_analysis tests\test_module_15.py
    .\.venv\Scripts\python.exe -m pytest -q