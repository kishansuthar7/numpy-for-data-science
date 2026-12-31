"""Exercise 01: Sampling rate, sample spacing, and Nyquist frequency."""

import numpy as np


def main() -> None:
    sampling_rate = 100.0
    duration = 2.0
    sample_count = int(sampling_rate * duration)
    time = np.arange(sample_count) / sampling_rate
    signal = np.sin(2 * np.pi * 10.0 * time)

    print("EXERCISE 01: SAMPLING BASICS")
    print("Sampling rate:", sampling_rate, "Hz")
    print("Sample count:", sample_count)
    print("Sample spacing:", 1 / sampling_rate, "seconds")
    print("Duration:", sample_count / sampling_rate, "seconds")
    print("Nyquist frequency:", sampling_rate / 2, "Hz")
    print("10 Hz signal first samples:", np.round(signal[:5], 4))
    print("Sampling fundamentals completed")


if __name__ == "__main__":
    main()
