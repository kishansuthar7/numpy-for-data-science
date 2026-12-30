"""Exercise 06: Profiling Basics with cProfile and perf_counter."""

import cProfile
import io
import pstats
from statistics import median
from time import perf_counter

import numpy as np


def summarize(values: np.ndarray) -> tuple[float, float]:
    """Calculate mean and standard deviation."""
    return float(np.mean(values)), float(np.std(values))


def benchmark_summary(values: np.ndarray, repeats: int = 5) -> float:
    """Measure median summary execution time."""
    timings = []

    for _ in range(repeats):
        start = perf_counter()
        summarize(values)
        timings.append(perf_counter() - start)

    return median(timings)


def main() -> None:
    values = np.linspace(1, 100, 50_000)

    print("EXERCISE 06: PROFILING BASICS")
    print("-" * 50)
    print(f"Median summary time: {benchmark_summary(values):.8f} seconds")

    profiler = cProfile.Profile()
    profiler.enable()

    for _ in range(200):
        summarize(values)

    profiler.disable()

    output = io.StringIO()
    pstats.Stats(profiler, stream=output).sort_stats("cumulative").print_stats(5)

    print("\nProfiling completed")
    print("Top profiling entries:")
    print(output.getvalue())
    print(
        "perf_counter measures elapsed time; cProfile records function-call statistics."
    )


if __name__ == "__main__":
    main()
