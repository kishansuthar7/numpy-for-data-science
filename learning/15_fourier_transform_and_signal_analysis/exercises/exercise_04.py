"""Exercise 04: Reconstruct a signal with inverse FFT."""

import numpy as np


def main() -> None:
    rng = np.random.default_rng(24)
    original = rng.normal(size=128)
    spectrum = np.fft.fft(original)
    reconstructed = np.fft.ifft(spectrum)

    print("EXERCISE 04: INVERSE FFT")
    print("Original shape:", original.shape)
    print("Spectrum dtype:", spectrum.dtype)
    print("Maximum reconstruction error:", np.max(np.abs(original - reconstructed)))
    print(
        "Reconstruction exact within tolerance:",
        np.allclose(original, reconstructed),
    )
    print("Inverse FFT reconstruction completed")


if __name__ == "__main__":
    main()
