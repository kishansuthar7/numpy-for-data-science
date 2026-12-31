"""Exercise 06: Reduce spectral leakage with a Hann window."""

import numpy as np


def leakage_ratio(
    signal: np.ndarray,
    window: np.ndarray,
    sampling_rate: float,
    target_frequency: float,
) -> float:
    """Measure spectral power outside a region around the target frequency."""
    spectrum = np.abs(np.fft.rfft(signal * window)) ** 2
    frequencies = np.fft.rfftfreq(signal.size, d=1 / sampling_rate)
    outside = np.abs(frequencies - target_frequency) > 1.5
    return float(np.sum(spectrum[outside]) / np.sum(spectrum))


def main() -> None:
    sampling_rate = 128.0
    sample_count = 256
    target_frequency = 5.3
    time = np.arange(sample_count) / sampling_rate
    signal = np.sin(2 * np.pi * target_frequency * time)

    rectangular = np.ones(sample_count)
    hann = np.hanning(sample_count)

    rectangular_leakage = leakage_ratio(
        signal,
        rectangular,
        sampling_rate,
        target_frequency,
    )
    hann_leakage = leakage_ratio(
        signal,
        hann,
        sampling_rate,
        target_frequency,
    )

    print("EXERCISE 06: WINDOWING")
    print("Target frequency:", target_frequency, "Hz")
    print("Rectangular leakage ratio:", rectangular_leakage)
    print("Hann leakage ratio:", hann_leakage)
    print("Hann window reduced leakage:", hann_leakage < rectangular_leakage)
    print("Windowing and leakage analysis completed")


if __name__ == "__main__":
    main()
