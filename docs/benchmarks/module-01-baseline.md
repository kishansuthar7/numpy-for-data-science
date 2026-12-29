# Module 01 — Local benchmark baseline

**Recorded:** 2026-12-29
**Purpose:** Compare one equivalent element-wise multiplication workload on
the learner's computer. These figures are observations, not universal claims.

## Environment

- OS: Windows 10 (reported environment)
- CPU: Intel Core i5-6300U
- Python: 3.13.5
- NumPy: 2.6.0
- Number of values: 300,000
- Operation: multiply every value by 2
- Timing: `timeit.repeat`, 5 repeats with 3 operations per repeat; median per operation

## Observed results

| Measurement | Python list | NumPy array |
|---|---:|---:|
| Approximate memory | 10.30 MiB | 2.29 MiB |
| Median execution time | 114.921 ms | 2.015 ms |

- Observed memory ratio (list / array): approximately **4.50×**.
- Observed execution-time ratio (list / array): approximately **57.02×**.
- The NumPy array used approximately **77.8% less memory** than the measured list.

## Interpretation and limitations

The Python-list estimate adds the list container size and the sizes of its
referenced integer objects using `sys.getsizeof`. The NumPy array measurement
uses an owning `int64` array; `nbytes` reports its element buffer, while
`sys.getsizeof` includes the array object's reported size and data buffer.
These measurements are runtime-specific estimates, not process-wide RSS.

The timing comparison performs the same multiplication and allocates a result
in each implementation. Results depend on hardware, system load, Python and
NumPy builds, data type, array size, and operation. Re-run the benchmark before
using the numbers in another environment. Do not present 57.02× as a general
NumPy speed guarantee.
