"""Exercise 02: Compute a full complex FFT and its frequency bins."""

import numpy as np


def main() -> None:
    sampling_rate = 16.0
    sample_count = 16
    time = np.arange(sample_count) / sampling_rate
    signal = np.sin(2 * np.pi * 2 * time) + 0.5 * np.cos(2 * np.pi * 3 * time)

    spectrum = np.fft.fft(signal)
    frequencies = np.fft.fftfreq(sample_count, d=1 / sampling_rate)
    shifted_spectrum = np.fft.fftshift(spectrum)
    shifted_frequencies = np.fft.fftshift(frequencies)
    restored_order = np.fft.ifftshift(shifted_spectrum)

    print("EXERCISE 02: FULL FFT")
    print("Signal:", np.round(signal, 3))
    print("FFT magnitudes:", np.round(np.abs(spectrum), 3))
    print("Frequency bins:", frequencies)
    print("Shifted frequencies:", shifted_frequencies)
    print("Shift reversal exact:", np.allclose(restored_order, spectrum))
    print("Complex FFT values:", np.iscomplexobj(spectrum))
    print("Full FFT computation completed")


if __name__ == "__main__":
    main()
