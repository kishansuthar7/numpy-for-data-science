# Module 12: NumPy Input and Output

## Overview

This module covers reading and writing numerical datasets using NumPy.
The practical scenario is a retail analytics pipeline that exchanges
data through CSV files and NumPy binary formats.

## Learning Objectives

- Save and load arrays using NPY.
- Read and write human-readable CSV and TXT data.
- Handle missing numeric fields with genfromtxt.
- Store multiple named arrays using NPZ.
- Compare compressed and uncompressed NPZ archives.
- Load NPY arrays using memory mapping.
- Create and write memory-mapped arrays in batches.
- Understand raw binary input and output.
- Build a repeatable retail data-loading pipeline.

## Topics Covered

| Topic | NumPy concepts |
|---|---|
| NPY | save, load |
| Text I/O | savetxt, loadtxt |
| Missing values | genfromtxt, usemask, filling_values |
| Multiple arrays | savez |
| Compression | savez_compressed |
| Memory mapping | memmap, mmap_mode, open_memmap |
| Raw binary | tofile, fromfile |
| Integration | CSV ingestion, validation, NPY and NPZ output |

## Project Structure

    12_numpy_input_and_output/
    ├── README.md
    ├── examples/
    │   └── 01_numpy_input_and_output.py
    └── exercises/
        ├── exercise_01.py through exercise_08.py

## Execution

    .\.venv\Scripts\python.exe learning\12_numpy_input_and_output\examples\01_numpy_input_and_output.py

## Important Notes

- NPY is NumPy's binary format for one array. It preserves dtype and shape.
- NPZ is an archive containing multiple NPY arrays.
- savez creates an uncompressed archive; savez_compressed compresses it.
- Compression effectiveness depends on the data. It is not guaranteed to make every file smaller.
- NpzFile is dictionary-like and should be closed, preferably with a with statement.
- loadtxt is suitable for regularly formatted numeric text files.
- genfromtxt is useful when text files contain missing numeric values.
- savetxt writes human-readable one- or two-dimensional arrays.
- Use allow_pickle=False for data that does not require Python object arrays.
- Never load untrusted pickle-backed object arrays.
- mmap_mode can map an NPY file so that slices can be accessed without loading the entire array into a normal in-memory array.
- open_memmap can create or open NPY files for mapped access and batch writing.
- Memory mapping does not provide compression or general-purpose chunking.
- Raw tofile/fromfile data does not preserve dtype, shape, or byte-order metadata. The reader must supply the correct metadata.
- Prefer NPY/NPZ over raw binary for ordinary NumPy persistence.
- Masked arrays and arbitrary ndarray subclasses are not automatically preserved by ordinary NPY saving.
- Temporary demonstration files are created in temporary directories and removed after each script.

## Practical Project

Retail Data Input and Output Pipeline:

- Read product sales from CSV.
- Parse missing numeric values.
- Store one array in NPY.
- Store multiple related arrays in NPZ.
- Compare compressed and uncompressed archives.
- Load large NPY arrays with memory mapping.
- Write data in batches using open_memmap.
- Produce a compact data-quality summary.

## Quality Checks

    .\.venv\Scripts\python.exe -m ruff format learning\12_numpy_input_and_output tests\test_module_12.py
    .\.venv\Scripts\python.exe -m ruff check learning\12_numpy_input_and_output tests\test_module_12.py
    .\.venv\Scripts\python.exe -m pytest -q