"""Exercise 08: Build a safe retail data-loading pipeline."""

import tempfile
from pathlib import Path

import numpy as np


def main() -> None:
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        source = root / "retail.csv"
        source.write_text(
            "store,laptop,mouse\nJaipur,12,25\nDelhi,9,\nMumbai,7,20\n",
            encoding="utf-8",
        )
        parsed = np.genfromtxt(
            source,
            delimiter=",",
            skip_header=1,
            usecols=(1, 2),
            dtype=np.float64,
            missing_values="",
            filling_values=np.nan,
        )
        valid_counts = np.sum(~np.isnan(parsed), axis=0)
        totals = np.nansum(parsed, axis=0)
        means = np.divide(
            totals,
            valid_counts,
            out=np.full(totals.shape, np.nan, dtype=np.float64),
            where=valid_counts > 0,
        )

        cleaned_path = root / "cleaned.npy"
        np.save(cleaned_path, parsed, allow_pickle=False)
        restored = np.load(cleaned_path, allow_pickle=False)

        summary_path = root / "summary.npz"
        np.savez_compressed(
            summary_path,
            valid_counts=valid_counts,
            means=means,
            allow_pickle=False,
        )
        with np.load(summary_path, allow_pickle=False) as summary:
            print("EXERCISE 08: RETAIL DATA I/O PIPELINE")
            print("Parsed sales:\n", parsed)
            print("Valid counts:", summary["valid_counts"])
            print("Product means:", summary["means"])
            print(
                "Cleaned NPY round-trip:",
                np.allclose(restored, parsed, equal_nan=True),
            )
            print("Summary archive keys:", summary.files)

        print("Retail data I/O pipeline completed")


if __name__ == "__main__":
    main()
