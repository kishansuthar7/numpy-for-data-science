# Module 14: Advanced Date and Time Operations

## Overview

This module covers NumPy date/time dtypes, date arithmetic, missing dates,
business-day calendars, and time-based aggregation.

The practical scenario is a retail delivery system that measures order-to-delivery
time, handles pending deliveries, applies business holidays, and reports revenue
by month.

## Learning Objectives

- Create date and timestamp arrays with datetime64 resolutions.
- Inspect datetime dtype units using datetime_data.
- Generate calendar sequences with arange.
- Add and subtract timedelta64 values.
- Convert durations into days, hours, minutes, or seconds.
- Detect missing dates with isnat.
- Use datetime_as_string for controlled display.
- Configure business-day calendars and holidays.
- Calculate business-day counts and offsets.
- Aggregate transactions by month.
- Build a delivery SLA analysis pipeline.

## Topics Covered

| Topic | NumPy concepts |
|---|---|
| Date/time dtypes | datetime64, timedelta64, dtype units |
| Date sequences | arange, calendar buckets |
| Arithmetic | Date offsets, duration subtraction |
| Resolution | D, h, m, s, ms, us, ns |
| Missing dates | NaT, isnat |
| Formatting | datetime_as_string, datetime_data |
| Business days | busdaycalendar, is_busday |
| Business durations | busday_count, busday_offset |
| Time aggregation | Month buckets, unique, bincount |
| Integration | Delivery lead time and SLA analysis |

## Project Structure

    14_advanced_date_and_time_operations/
    ├── README.md
    ├── examples/
    │   └── 01_advanced_date_and_time_operations.py
    └── exercises/
        ├── exercise_01.py through exercise_08.py

## Execution

    .\.venv\Scripts\python.exe learning\14_advanced_date_and_time_operations\examples\01_advanced_date_and_time_operations.py

## Important Notes

- datetime64 stores date/time values at a specified resolution.
- timedelta64 represents a difference or duration, not a calendar timestamp.
- A date minus another date produces a timedelta.
- Convert a duration to a chosen unit by dividing by np.timedelta64(1, unit).
- NaT means Not-a-Time; use np.isnat to detect it.
- Missing datetime arithmetic usually propagates NaT; filter incomplete records before calculating summary statistics.
- Month and year lengths vary. Do not assume every month has a fixed number of days.
- Casting a day to datetime64[M] creates a month bucket, useful for grouping.
- busday_count counts valid business days in a half-open interval: start is included and end is excluded.
- busday_offset first rolls a non-business date according to its roll rule, then applies the requested business-day offset.
- Business-day functions support weekmasks and explicit holidays. They do not automatically know a country's complete public-holiday calendar.
- NumPy datetime64 does not store timezone-aware timestamps. Normalize timezone-aware source timestamps before converting them to NumPy datetime arrays.
- Day-level business-day functions use datetime64[D] inputs.
- The delivery SLA example uses a 5-calendar-day commitment (order_date + 5 days). The business-day calculation in section 6 is separate and does not determine SLA status.
- Calendar arithmetic and elapsed-time arithmetic are different: a month is not a fixed duration in seconds.

## Practical Project

Retail Delivery and SLA Intelligence:

- Calculate calendar lead times.
- Exclude pending deliveries from completed-order averages.
- Calculate business-day lead times with a custom holiday calendar.
- Identify late, on-time, and pending deliveries.
- Aggregate sales revenue by month.
- Inspect date resolutions and missing dates.

## Quality Checks

    .\.venv\Scripts\python.exe -m ruff format learning\14_advanced_date_and_time_operations tests\test_module_14.py
    .\.venv\Scripts\python.exe -m ruff check learning\14_advanced_date_and_time_operations tests\test_module_14.py
    .\.venv\Scripts\python.exe -m pytest -q