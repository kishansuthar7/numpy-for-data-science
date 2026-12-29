# NumPy for Data Science

A practical, code-first NumPy repository covering numerical computing, data
analysis, and the mathematical foundations used in machine learning.

> Learning pace is flexible. Progress is measured by concepts understood,
> working implementations, tests, and documented results—not elapsed days.

## Learning goals

- Understand arrays, shapes, dtypes, indexing, and memory behaviour.
- Manipulate numerical datasets safely and efficiently.
- Apply statistical operations, broadcasting, and vectorization.
- Use NumPy linear algebra for machine-learning calculations.
- Write readable, reusable, tested Python code.
- Build independent portfolio projects around meaningful problems.

## Repository structure

```text
numpy-for-data-science/
├── docs/
│   └── benchmarks/       # Measured results and environment notes
├── learning/
│   └── 01_fundamentals/
│       ├── examples/     # Topic demonstrations
│       └── exercises/    # Practical exercises
├── scripts/              # Small project utilities
├── src/                  # Reusable package code as it is introduced
├── tests/                # Automated tests
├── outputs/              # Generated outputs (not committed)
├── .gitignore
├── pyproject.toml
├── requirements.txt
├── requirements-dev.txt
├── PROGRESS.md
└── README.md
```

## Environment setup (Windows PowerShell)

Run these commands from the repository root:

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -c "import numpy as np; print('NumPy:', np.__version__)"
```

Virtual-environment activation is optional. Calling `.venv\Scripts\python.exe`
directly avoids PowerShell execution-policy issues.

## Run tests and quality checks

```powershell
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\ruff.exe check .
.\.venv\Scripts\ruff.exe format --check .
```

## Current learning module

**Module 01 — Python Lists vs NumPy Arrays**

- Main demonstration: `learning/01_fundamentals/examples/`
- Five practical exercises: `learning/01_fundamentals/exercises/`
- Module guide: `learning/01_fundamentals/README.md`
- Local benchmark record: `docs/benchmarks/module-01-baseline.md`

## How we work

1. Understand the concept and its real-world use.
2. Implement examples in normal `.py` files (not notebooks).
3. Complete exercises and inspect actual outputs.
4. Run tests and static quality checks.
5. Review code, documentation, and repository hygiene.
6. Commit a coherent, tested milestone with a meaningful message.

No fixed study schedule and no artificial commit activity. Only meaningful,
reviewed work is committed.

## Git workflow

This repository is intended to be pushed to the public GitHub repository
`kishansuthar7/numpy-for-data-science`. Never commit `.venv`, secrets, or
large generated files. Stage only intended source, tests, and documentation.

## Quality standards

- Clear names and focused functions.
- Type hints and docstrings where they improve clarity.
- Input validation and edge-case tests where applicable.
- Reproducible experiments and genuine measurements.
- Documented limitations; no invented results or performance claims.

## License

No license has been added yet. Until a license is selected, the repository's
contents are not automatically granted an open-source reuse license.
