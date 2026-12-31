"""Module 12: NumPy input and output.

Scenario: Retail sales records move between human-readable CSV files and
NumPy binary formats. Larger arrays are processed with memory mapping.
"""

from __future__ import annotations

import tempfile
from pathlib import Path

import numpy as np


def main() -> None:
    stores = np.array(["Jaipur", "Delhi", "Mumbai", "Bengaluru"])
    products = np.array(["Laptop", "Mouse", "Keyboard"])
    sales = np.array(
        [[12, 25, 18], [9, 30, 14], [7, 20, 22], [15, 27, 19]],
        dtype=np.int64,
    )
    prices = np.array([65000.0, 800.0, 2500.0], dtype=np.float64)

    with tempfile.TemporaryDirectory(prefix="numpy_module12_") as temp_dir:
        root = Path(temp_dir)

        print("=" * 68)
        print("              RETAIL NUMPY INPUT / OUTPUT PIPELINE")
        print("=" * 68)

        print("\n1. NPY: SAVE AND LOAD ONE ARRAY")
        npy_path = root / "sales.npy"
        np.save(npy_path, sales, allow_pickle=False)
        loaded_sales = np.load(npy_path, allow_pickle=False)
        print("File:", npy_path.name)
        print("Loaded shape:", loaded_sales.shape)
        print("Loaded dtype:", loaded_sales.dtype)
        print("Round-trip exact:", np.array_equal(sales, loaded_sales))

        print("\n2. TEXT CSV: SAVETXT AND LOADTXT")
        csv_path = root / "sales.csv"
        np.savetxt(
            csv_path,
            sales,
            delimiter=",",
            fmt="%d",
            header=",".join(products.tolist()),
            comments="",
        )
        loaded_csv = np.loadtxt(
            csv_path,
            delimiter=",",
            skiprows=1,
            dtype=np.int64,
        )
        print("CSV header:", csv_path.read_text(encoding="utf-8").splitlines()[0])
        print("CSV loaded shape:", loaded_csv.shape)
        print("CSV round-trip exact:", np.array_equal(sales, loaded_csv))

        print("\n3. GENFROMTXT: MISSING VALUES")
        missing_csv = root / "incomplete_sales.csv"
        missing_csv.write_text(
            "store,laptop,mouse,keyboard\nJaipur,12,25,18\nDelhi,9,,14\nMumbai,7,20,\n",
            encoding="utf-8",
        )
        parsed = np.genfromtxt(
            missing_csv,
            delimiter=",",
            skip_header=1,
            usecols=(1, 2, 3),
            dtype=np.float64,
            missing_values="",
            filling_values=np.nan,
        )
        print("Parsed numeric data:\n", parsed)
        print("Missing count:", np.count_nonzero(np.isnan(parsed)))

        masked = np.genfromtxt(
            missing_csv,
            delimiter=",",
            skip_header=1,
            usecols=(1, 2, 3),
            dtype=np.float64,
            missing_values="",
            usemask=True,
        )
        print(
            "Masked missing count:",
            np.count_nonzero(np.ma.getmaskarray(masked)),
        )

        print("\n4. NPZ: MULTIPLE ARRAYS IN ONE ARCHIVE")
        archive_path = root / "retail_data.npz"
        np.savez(
            archive_path,
            sales=sales,
            prices=prices,
            stores=stores,
            products=products,
            allow_pickle=False,
        )
        with np.load(archive_path, allow_pickle=False) as archive:
            print("Archive keys:", archive.files)
            print("Sales restored:", np.array_equal(archive["sales"], sales))
            print("Prices restored:", np.array_equal(archive["prices"], prices))

        print("\n5. COMPRESSED NPZ")
        compressed_path = root / "retail_data_compressed.npz"
        plain_large_path = root / "retail_data_large.npz"
        large_sales = np.tile(sales, (1000, 1))

        np.savez(
            plain_large_path,
            sales=large_sales,
            allow_pickle=False,
        )
        np.savez_compressed(
            compressed_path,
            sales=large_sales,
            allow_pickle=False,
        )
        print("Uncompressed NPZ bytes:", plain_large_path.stat().st_size)
        print("Compressed NPZ bytes:", compressed_path.stat().st_size)
        with np.load(compressed_path, allow_pickle=False) as compressed:
            print("Compressed array shape:", compressed["sales"].shape)

        print("\n6. MEMORY-MAPPED NPY LOADING")
        mmap_path = root / "large_sales.npy"
        np.save(mmap_path, large_sales, allow_pickle=False)
        mapped = np.load(mmap_path, mmap_mode="r", allow_pickle=False)
        print("Mapped type:", type(mapped).__name__)
        print("Mapped shape:", mapped.shape)
        print("First two rows:\n", mapped[:2])
        print("Mapped slice sum:", int(np.sum(mapped[:10])))
        del mapped

        print("\n7. OPEN_MEMMAP: WRITE IN BATCHES")
        batch_path = root / "batch_sales.npy"
        writable_map = np.lib.format.open_memmap(
            batch_path,
            mode="w+",
            dtype=np.int32,
            shape=(6, 3),
        )
        writable_map[:3] = sales[:3]
        writable_map[3:] = sales[1:]
        writable_map.flush()
        del writable_map

        restored_batches = np.load(
            batch_path,
            mmap_mode="r",
            allow_pickle=False,
        )
        print("Batched array shape:", restored_batches.shape)
        print("Batched array first column:", restored_batches[:, 0])
        del restored_batches

        print("\n8. RAW BINARY: TOFILE AND FROMFILE")
        raw_path = root / "sales_raw.bin"
        sales.tofile(raw_path)
        restored_raw = np.fromfile(raw_path, dtype=sales.dtype).reshape(sales.shape)
        print("Raw file bytes:", raw_path.stat().st_size)
        print("Raw round-trip exact:", np.array_equal(sales, restored_raw))
        print("Shape and dtype were supplied separately during reading.")

        print("\n9. DATA EXCHANGE DECISION")
        revenue = sales * prices[np.newaxis, :]
        print("Total revenue:", f"Rs. {np.sum(revenue):,.2f}")
        print("Human-readable exchange: CSV")
        print("NumPy-native single array: NPY")
        print("Several NumPy arrays: NPZ")
        print("Large partial access: memory mapping")
        print("Temporary demo files are automatically cleaned up.")

        print("\n" + "=" * 68)
        print("NUMPY INPUT AND OUTPUT PIPELINE COMPLETED")
        print("=" * 68)


if __name__ == "__main__":
    main()
