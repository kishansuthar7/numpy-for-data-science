"""Exercise 08: Integrated vibration sensor FFT analysis."""

import numpy as np


def main() -> None:
    sampling_rate = 256.0
    sample_count = 1024
    time = np.arange(sample_count) / sampling_rate
    rng = np.random.default_rng(2026)

    useful = 1.8 * np.sin(2 * np.pi * 12.0 * time) + 0.6 * np.sin(
        2 * np.pi * 20.0 * time
    )
    machine_noise = 0.5 * np.sin(2 * np.pi * 50.0 * time)
    observed = useful + machine_noise + rng.normal(0, 0.12, sample_count)

    spectrum = np.fft.rfft(observed)
    frequencies = np.fft.rfftfreq(sample_count, d=1 / sampling_rate)
    amplitudes = np.abs(spectrum) / sample_count
    amplitudes[1:-1] *= 2
    peak_indices = np.argsort(amplitudes[1:])[-3:][::-1] + 1

    filtered_spectrum = spectrum.copy()
    filtered_spectrum[frequencies > 25.0] = 0
    filtered = np.fft.irfft(filtered_spectrum, n=sample_count)

    raw_rmse = np.sqrt(np.mean((observed - useful) ** 2))
    filtered_rmse = np.sqrt(np.mean((filtered - useful) ** 2))

    print("EXERCISE 08: INTEGRATED SENSOR PIPELINE")
    print("Detected dominant frequencies:", frequencies[peak_indices])
    print("Detected amplitudes:", amplitudes[peak_indices])
    print("Raw RMSE vs useful signal:", raw_rmse)
    print("Filtered RMSE:", filtered_rmse)
    print("Filtering improved signal:", filtered_rmse < raw_rmse)

    grid_rows, grid_columns = np.mgrid[:32, :32]
    sensor_grid = np.sin(2 * np.pi * 4 * grid_rows / 32) + 0.5 * np.cos(
        2 * np.pi * 3 * grid_columns / 32
    )
    grid_spectrum = np.fft.fft2(sensor_grid)
    grid_restored = np.fft.ifft2(grid_spectrum).real

    print("2D sensor grid shape:", sensor_grid.shape)
    print("2D FFT round-trip:", np.allclose(sensor_grid, grid_restored))
    print("Sensor FFT pipeline completed")


if __name__ == "__main__":
    main()
