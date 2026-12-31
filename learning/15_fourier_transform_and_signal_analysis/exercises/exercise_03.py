"""Exercise 03: Use rfft and rfftfreq with one-sided amplitude scaling."""

import numpy as np


def main() -> None:
    sampling_rate = 64.0
    sample_count = 256
    time = np.arange(sample_count) / sampling_rate
    signal = 1.5 * np.sin(2 * np.pi * 3.0 * time) + 0.75 * np.cos(
        2 * np.pi * 7.0 * time
    )

    spectrum = np.fft.rfft(signal)
    frequencies = np.fft.rfftfreq(sample_count, d=1 / sampling_rate)
    amplitudes = np.abs(spectrum) / sample_count
    amplitudes[1:-1] *= 2

    top = np.argsort(amplitudes[1:])[-2:][::-1] + 1

    print("EXERCISE 03: REAL FFT")
    print("rFFT output length:", spectrum.size)
    print("Expected output length:", sample_count // 2 + 1)
    print("Dominant frequencies:", frequencies[top])
    print("Recovered amplitudes:", np.round(amplitudes[top], 4))
    print("One-sided amplitude spectrum completed")


if __name__ == "__main__":
    main()
