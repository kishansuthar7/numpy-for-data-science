"""Exercise 07: Remove high-frequency components with an FFT low-pass filter."""

import numpy as np


def lowpass_filter(
    signal: np.ndarray,
    sampling_rate: float,
    cutoff_frequency: float,
) -> np.ndarray:
    """Keep rFFT bins at or below a chosen cutoff frequency."""
    values = np.asarray(signal, dtype=np.float64)

    if values.ndim != 1 or values.size < 2:
        raise ValueError("signal must be a 1D array with at least two samples")
    if not np.all(np.isfinite(values)):
        raise ValueError("signal must contain finite values")
    if not np.isfinite(sampling_rate) or sampling_rate <= 0:
        raise ValueError("sampling_rate must be positive and finite")
    if not 0 < cutoff_frequency <= sampling_rate / 2:
        raise ValueError("cutoff must be in (0, Nyquist]")

    frequencies = np.fft.rfftfreq(values.size, d=1 / sampling_rate)
    spectrum = np.fft.rfft(values)
    spectrum[frequencies > cutoff_frequency] = 0
    return np.fft.irfft(spectrum, n=values.size)


def main() -> None:
    sampling_rate = 128.0
    sample_count = 512
    time = np.arange(sample_count) / sampling_rate
    useful = np.sin(2 * np.pi * 5 * time)
    interference = 0.4 * np.sin(2 * np.pi * 35 * time)
    noisy = useful + interference

    filtered = lowpass_filter(noisy, sampling_rate, 10.0)
    raw_rmse = np.sqrt(np.mean((noisy - useful) ** 2))
    filtered_rmse = np.sqrt(np.mean((filtered - useful) ** 2))

    print("EXERCISE 07: FFT LOW-PASS FILTER")
    print("Raw RMSE:", raw_rmse)
    print("Filtered RMSE:", filtered_rmse)
    print("Error reduced:", filtered_rmse < raw_rmse)
    print("Filtered signal matches useful component:", np.allclose(filtered, useful))
    print("FFT filtering completed")


if __name__ == "__main__":
    main()
