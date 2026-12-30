# Module 06: Random Number Generation and Probability

## Overview

This module explores random number generation, probability distributions,
sampling, and simulation techniques using NumPy.

The practical scenario is retail inventory demand simulation.

## Learning Objectives

- Generate reproducible random numbers.
- Understand NumPy random generators.
- Perform random sampling with and without replacement.
- Shuffle and permute arrays.
- Work with uniform, normal, binomial, and Poisson distributions.
- Estimate probability through simulation.
- Implement Monte Carlo experiments.
- Understand sampling distributions and the Central Limit Theorem.
- Simulate inventory demand and stockout risk.

## Topics Covered

| Topic | NumPy Concepts |
|---|---|
| Random Generation | default_rng, random, integers |
| Sampling | choice, replacement, probabilities |
| Shuffling | shuffle, permutation |
| Distributions | uniform, normal, binomial, poisson |
| Probability | Empirical probability |
| Simulation | Coin toss, dice experiments |
| Sampling Distribution | Sample means, CLT |
| Practical Project | Inventory demand simulation |

## Project Structure

```text
06_random_number_generation_and_probability/
├── README.md
├── examples/
│   └── 01_random_generation_and_probability.py
└── exercises/
    ├── exercise_01.py
    ├── exercise_02.py
    ├── exercise_03.py
    ├── exercise_04.py
    ├── exercise_05.py
    ├── exercise_06.py
    ├── exercise_07.py
    └── exercise_08.py
```

## Execution

Run from the repository root:

```powershell
.\.venv\Scripts\python.exe learning\06_random_number_generation_and_probability\examples\01_random_generation_and_probability.py
```

## Important Notes

- Prefer `np.random.default_rng()` for modern random generation.
- A fixed seed makes an experiment reproducible.
- `rng.integers(1, 7)` generates integers from 1 through 6.
- The upper bound of `integers()` is exclusive.
- Sampling with replacement allows repeated selections.
- Sampling without replacement does not allow repeated selections.
- Random simulations estimate probabilities; they do not guarantee exact theoretical results.
- A Poisson distribution can model event counts over a fixed interval under suitable assumptions.
- Simulated inventory demand is only as realistic as its assumed demand distribution.

## Quality Checks

```powershell
.\.venv\Scripts\python.exe -m ruff format learning\06_random_number_generation_and_probability

.\.venv\Scripts\python.exe -m ruff check learning\06_random_number_generation_and_probability

.\.venv\Scripts\python.exe -m pytest -q
```