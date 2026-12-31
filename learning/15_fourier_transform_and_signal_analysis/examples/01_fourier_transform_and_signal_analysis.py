"""Module 15: Fourier Transform and Signal Analysis.

Scenario: Analyze vibration sensor signals from retail warehouse equipment.
Separate useful low-frequency patterns from high-frequency interference.
"""

from __future__ import annotations

import numpy as np


def validate_signal(signal: np.ndarray, sampling_rate: float) -> np.ndarray:
    """Validate and return a finite, real, one-dimensional signal."""
    array = np.asarray(signal)
    if array.ndim != 1 or array.size < 2:
        raise ValueError(
            "signal must be a one-dimensional array with at least 2 samples"
        )
    if not np.issubdtype(array.dtype, np.number):
        raise TypeError("signal must contain numeric values")
    if np.issubdtype(array.dtype, np.complexfloating):
        raise TypeError("signal must contain real values")
    if not np.all(np.isfinite(array)):
        raise ValueError("signal must contain only finite values")
    if not np.isfinite(sampling_rate) or sampling_rate <= 0:
        raise ValueError("sampling_rate must be a positive finite number")
    return array.astype(np.float64, copy=False)


def single_sided_amplitude(
    signal: np.ndarray,
    sampling_rate: float,
) -> tuple[np.ndarray, np.ndarray]:
    """Return rFFT frequencies and correctly scaled one-sided amplitudes."""
    values = validate_signal(signal, sampling_rate)
    n_samples = values.size
    spectrum = np.fft.rfft(values)
    amplitudes = np.abs(spectrum) / n_samples

    if n_samples % 2 == 0:
        amplitudes[1:-1] *= 2
    else:
        amplitudes[1:] *= 2

    frequencies = np.fft.rfftfreq(n_samples, d=1.0 / sampling_rate)
    return frequencies, amplitudes


def lowpass_filter(
    signal: np.ndarray,
    sampling_rate: float,
    cutoff_frequency: float,
) -> np.ndarray:
    """Remove rFFT bins above cutoff_frequency and reconstruct a real signal."""
    values = validate_signal(signal, sampling_rate)
    nyquist = sampling_rate / 2.0

    if (
        not np.isfinite(cutoff_frequency)
        or cutoff_frequency <= 0
        or cutoff_frequency > nyquist
    ):
        raise ValueError("cutoff_frequency must be in (0, Nyquist]")

    spectrum = np.fft.rfft(values)
    frequencies = np.fft.rfftfreq(values.size, d=1.0 / sampling_rate)
    spectrum[frequencies > cutoff_frequency] = 0

    return np.fft.irfft(spectrum, n=values.size)


def main() -> None:
    sampling_rate = 128.0
    sample_count = 1024
    sample_spacing = 1.0 / sampling_rate
    time = np.arange(sample_count) * sample_spacing
    rng = np.random.default_rng(42)

    useful_signal = 2.0 * np.sin(2 * np.pi * 5.0 * time) + 0.8 * np.sin(
        2 * np.pi * 18.0 * time
    )
    interference = 0.5 * np.sin(2 * np.pi * 35.0 * time)
    noise = rng.normal(0.0, 0.15, sample_count)
    observed_signal = useful_signal + interference + noise

    print("=" * 68)
    print("          WAREHOUSE SENSOR FOURIER ANALYSIS")
    print("=" * 68)

    print("\n1. SAMPLING AND NYQUIST FREQUENCY")
    print("Sampling rate (Hz):", sampling_rate)
    print("Sample count:", sample_count)
    print("Sample spacing (seconds):", sample_spacing)
    print("Signal duration (seconds):", sample_count / sampling_rate)
    print("Nyquist frequency (Hz):", sampling_rate / 2)
    print("Frequency resolution (Hz):", sampling_rate / sample_count)

    print("\n2. TIME-DOMAIN SIGNAL")
    print("Useful frequencies (Hz):", [5.0, 18.0])
    print("Interference frequency (Hz):", 35.0)
    print("Observed first 8 samples:", np.round(observed_signal[:8], 4))
    print("Observed mean:", float(np.mean(observed_signal)))

    print("\n3. FULL FFT AND FREQUENCY BINS")
    full_spectrum = np.fft.fft(observed_signal)
    full_frequencies = np.fft.fftfreq(
        sample_count,
        d=sample_spacing,
    )
    shifted_spectrum = np.fft.fftshift(full_spectrum)
    shifted_frequencies = np.fft.fftshift(full_frequencies)

    print("Full FFT shape:", full_spectrum.shape)
    print("First frequency bins:", full_frequencies[:6])
    print("Shifted frequency range:", shifted_frequencies[[0, -1]])
    print(
        "Shift reversal exact:",
        np.allclose(np.fft.ifftshift(shifted_spectrum), full_spectrum),
    )
    print("Full spectrum contains complex values:", np.iscomplexobj(full_spectrum))

    print("\n4. REAL FFT AND SINGLE-SIDED AMPLITUDE")
    frequencies, amplitudes = single_sided_amplitude(
        observed_signal,
        sampling_rate,
    )
    non_dc_indices = np.arange(1, amplitudes.size)
    top_indices = non_dc_indices[np.argsort(amplitudes[non_dc_indices])[-5:][::-1]]

    print("rFFT shape:", np.fft.rfft(observed_signal).shape)
    print("Top frequency peaks (Hz):", frequencies[top_indices])
    print("Peak amplitudes:", np.round(amplitudes[top_indices], 4))
    print("Expected dominant components: 5 Hz and 18 Hz")

    print("\n5. PHASE SPECTRUM")
    phase_spectrum = np.angle(np.fft.rfft(observed_signal))
    peak_5_index = int(np.argmin(np.abs(frequencies - 5.0)))
    print("Phase at 5 Hz (radians):", float(phase_spectrum[peak_5_index]))
    print("Phase array shape:", phase_spectrum.shape)

    print("\n6. INVERSE FFT RECONSTRUCTION")
    reconstructed = np.fft.irfft(
        np.fft.rfft(observed_signal),
        n=sample_count,
    )
    reconstruction_error = float(np.max(np.abs(observed_signal - reconstructed)))
    print("Maximum reconstruction error:", reconstruction_error)
    print("Round-trip matches:", np.allclose(observed_signal, reconstructed))

    print("\n7. WINDOWING AND SPECTRAL LEAKAGE")
    window_count = 256
    window_time = np.arange(window_count) / sampling_rate
    off_bin_frequency = 5.3
    off_bin_signal = np.sin(2 * np.pi * off_bin_frequency * window_time)
    hann_window = np.hanning(window_count)

    rectangular_spectrum = np.abs(np.fft.rfft(off_bin_signal))
    hann_spectrum = np.abs(np.fft.rfft(off_bin_signal * hann_window))
    leakage_frequencies = np.fft.rfftfreq(
        window_count,
        d=sample_spacing,
    )
    outside_main_lobe = np.abs(leakage_frequencies - off_bin_frequency) > 1.5
    rectangular_power = rectangular_spectrum**2
    hann_power = hann_spectrum**2

    rectangular_leakage = np.sum(rectangular_power[outside_main_lobe]) / np.sum(
        rectangular_power
    )
    hann_leakage = np.sum(hann_power[outside_main_lobe]) / np.sum(hann_power)

    print("Off-bin signal frequency (Hz):", off_bin_frequency)
    print("Rectangular-window leakage ratio:", float(rectangular_leakage))
    print("Hann-window leakage ratio:", float(hann_leakage))
    print("Hann coherent gain:", float(np.mean(hann_window)))

    print("\n8. LOW-PASS FILTERING")
    filtered_signal = lowpass_filter(
        observed_signal,
        sampling_rate,
        cutoff_frequency=22.0,
    )
    raw_rmse = float(np.sqrt(np.mean((observed_signal - useful_signal) ** 2)))
    filtered_rmse = float(np.sqrt(np.mean((filtered_signal - useful_signal) ** 2)))

    print("Cutoff frequency (Hz):", 22.0)
    print("Raw signal RMSE vs useful signal:", raw_rmse)
    print("Filtered signal RMSE vs useful signal:", filtered_rmse)
    print("Filtering reduced error:", filtered_rmse < raw_rmse)

    print("\n9. FFT NORMALIZATION")
    for normalization in ("backward", "ortho", "forward"):
        transformed = np.fft.rfft(observed_signal, norm=normalization)
        restored = np.fft.irfft(
            transformed,
            n=sample_count,
            norm=normalization,
        )
        print(f"{normalization}: round-trip={np.allclose(restored, observed_signal)}")

    print("\n" + "=" * 68)
    print("FOURIER TRANSFORM ANALYSIS COMPLETED")
    print("=" * 68)


if __name__ == "__main__":
    main()
