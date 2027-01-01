# Repository and Learning Progress

This tracker separates repository implementation, automated verification,
and learner mastery. These are different things.

A script existing in the repository does not prove that its concepts have
been mastered. Passing a smoke test does not prove numerical correctness.

## Curriculum status

| Module | Topic | Repository material | Verification status |
|---|---|---|---|
| 01 | Fundamentals | Main example + 5 exercises | Script tests + byte-formatting regression |
| 02 | Indexing and slicing | Main example + 8 exercises | Threshold-boundary regression |
| 03 | Array manipulation | Main example + 8 exercises | Script smoke tests |
| 04 | Statistics and mathematics | Main example + 8 exercises | Script smoke tests |
| 05 | Broadcasting and vectorization | Main example + 8 exercises | Script smoke tests |
| 06 | Random generation and probability | Main example + 8 exercises | Zero-demand and positive-demand regression |
| 07 | Linear algebra | Main example + 8 exercises | Dedicated test suite pending |
| 08 | Performance and numerical quality | Main example + 8 exercises | Smoke tests + numerical transform and benchmark regressions |
| 09 | Sorting, searching, filtering, and set operations | Main example + 8 exercises | Primarily smoke tests |
| 10 | Missing data and masked arrays | Main example + 8 exercises | Primarily smoke tests |
| 11 | Structured and record arrays | Main example + 8 exercises | Primarily smoke tests |
| 12 | NumPy input and output | Main example + 8 exercises | Primarily smoke tests |
| 13 | String and byte operations | Main example + 8 exercises | Primarily smoke tests |
| 14 | Advanced date and time operations | Main example + 8 exercises | Primarily smoke tests |
| 15 | Fourier transform and signal analysis | Main example + 8 exercises | Focused numerical tests |
| 16 | Polynomial mathematics | Main example + 8 exercises | Focused numerical tests |
| 17 | Advanced NumPy operations | Main example + 8 exercises | Focused numerical tests |
| 18 | Retail Sales Intelligence capstone | Data generation, cleaning, analysis, reporting | Validation, numerical, and edge-case tests |

## Repository-level improvement plan

| Priority | Area | Status |
|---|---|---|
| High | Documentation consistency | In progress |
| High | Automated CI using GitHub Actions | Pending |
| High | Numerical correctness coverage in Modules 02–14 | Pending |
| Medium | Generated-artifact and `.gitignore` policy | Pending |
| Medium | Packaging configuration review | Pending |
| Medium | License decision | Pending |

## Known testing limitations

- Smoke tests verify execution and selected output markers.
- Modules 08–14 primarily have process-level smoke coverage.
- Module 07 does not yet have a dedicated test file.
- Modules 15–18 have comparatively stronger numerical assertions.
- Modules 02–06 have selected regression tests, but not comprehensive
  numerical coverage.

## Learner mastery checklist

For each module, confirm these independently:

- [ ] Explain the purpose of its NumPy operations.
- [ ] Explain the shapes, dimensions, dtypes, and meaning of its data.
- [ ] Run the example and interpret the actual output.
- [ ] Complete exercises independently.
- [ ] Explain important edge cases and limitations.
- [ ] Review the corresponding implementation and tests.

## Working principles

- No fixed study schedule.
- Prefer understanding over superficial completion.
- Record blockers and topics that need revision.
- Keep commits meaningful.
- Do not mark a module mastered merely because its scripts execute.