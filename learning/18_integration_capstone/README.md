# Module 18 - NumPy Integration Capstone

## Project: Retail Sales Intelligence System

### Business scenario
Analyze 90 days of retail sales across four products.

## Project objectives
1. Generate reproducible synthetic sales data.
2. Read and validate CSV data using NumPy.
3. Detect and handle missing observations.
4. Calculate product-wise and daily sales.
5. Calculate revenue using vectorized operations.
6. Aggregate sales by product category.
7. Calculate seven-day rolling averages.
8. Analyze weekday revenue.
9. Calculate product correlations.
10. Fit a trend using NumPy least squares.
11. Produce a seven-day baseline forecast.
12. Export results using compressed NPZ.

## NumPy concepts
- Array creation, indexing and slicing.
- Broadcasting and vectorization.
- Missing values and statistics.
- Random number generation.
- Advanced aggregation and einsum.
- Sliding windows and top-k selection.
- Datetime64 and weekday analysis.
- Linear algebra and least-squares fitting.
- CSV input and NPZ output.

## Project structure
learning/18_integration_capstone/
    README.md
    data/daily_sales.csv
    retail_capstone/__init__.py
    retail_capstone/data_generation.py
    retail_capstone/analytics.py
    outputs/
    run_capstone.py

tests/test_module_18.py

## Missing-value policy
Missing observations will be replaced using the mean of their product column.
Columns containing only missing values will be rejected.

## Metric interpretation

All downstream calculations use the cleaned sales matrix, including
mean-imputed observations.

Product, category, weekday, total-unit, and revenue aggregates therefore
include estimated values. They should not be interpreted as fully observed
transaction totals.

Rolling averages and the baseline forecast also use the cleaned data.
The console report displays the number of imputed observations per product.

## Forecasting
A least-squares linear trend will provide a seven-day baseline.
It does not explicitly model weekday seasonality or future events.

## Run from repository root
python learning\18_integration_capstone\run_capstone.py

## Run tests
python -m pytest tests\test_module_18.py -v

## Completion criteria
- Complete pipeline execution.
- Correct missing-value handling.
- Validated numerical calculations.
- Ruff formatting and lint checks passed.
- Full project test suite passed.