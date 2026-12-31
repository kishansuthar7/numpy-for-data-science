"""Exercise 05: Inspect the phase spectrum of a phase-shifted cosine."""

import numpy as np


def main() -> None:
    sampling_rate = 64.0
    sample_count = 256
    frequency = 5.0
    phase_shift = 0.4
    time = np.arange(sample_count) / sampling_rate
    signal = 1.2 * np.cos(2 * np.pi * frequency * time + phase_shift)

    spectrum = np.fft.rfft(signal)
    frequencies = np.fft.rfftfreq(sample_count, d=1 / sampling_rate)
    index = int(np.argmin(np.abs(frequencies - frequency)))
    phase = np.angle(spectrum[index])
    amplitude = 2 * np.abs(spectrum[index]) / sample_count

    print("EXERCISE 05: PHASE SPECTRUM")
    print("Target frequency:", frequency)
    print("Detected frequency:", frequencies[index])
    print("Expected phase:", phase_shift)
    print("Measured phase:", phase)
    print("Recovered amplitude:", amplitude)
    print("Phase spectrum analysis completed")


if __name__ == "__main__":
    main()
