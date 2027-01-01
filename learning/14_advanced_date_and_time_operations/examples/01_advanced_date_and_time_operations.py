"""Module 14: Advanced Date and Time Operations.

Scenario: A retailer analyzes order dates, delivery dates, reporting months,
service durations, and business-day delivery commitments.
"""

from __future__ import annotations

import numpy as np


def main() -> None:
    stores = np.array(["Jaipur", "Delhi", "Mumbai", "Bengaluru", "Jaipur"])
    order_dates = np.array(
        ["2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04", "2026-12-05"],
        dtype="datetime64[D]",
    )
    delivery_dates = np.array(
        ["2026-12-04", "2026-12-09", "2026-12-08", "NaT", "2026-12-12"],
        dtype="datetime64[D]",
    )

    print("=" * 68)
    print("          RETAIL DATE AND TIME INTELLIGENCE PIPELINE")
    print("=" * 68)

    print("\n1. DATETIME64 UNITS AND DISPLAY")
    timestamps = np.array(
        ["2026-12-01T09:30:15", "2026-12-01T14:45:00"],
        dtype="datetime64[s]",
    )
    print("Order dates:", order_dates)
    print("Timestamps:", timestamps)
    print("Date dtype metadata:", np.datetime_data(order_dates.dtype))
    print("Timestamp dtype metadata:", np.datetime_data(timestamps.dtype))
    print("Custom display:", np.datetime_as_string(timestamps, unit="m"))

    print("\n2. DATE RANGES AND CALENDAR COMPONENTS")
    december_days = np.arange(
        np.datetime64("2026-12-01"),
        np.datetime64("2026-12-08"),
        dtype="datetime64[D]",
    )
    print("First seven December dates:", december_days)
    print("Weekday numbers (Monday=0):", (december_days.astype("int64") + 3) % 7)
    print("Month buckets:", december_days.astype("datetime64[M]"))

    print("\n3. DATE ARITHMETIC AND DURATIONS")
    promised_dates = order_dates + np.timedelta64(3, "D")
    calendar_lead = delivery_dates - order_dates
    print("Three-day promise dates:", promised_dates)
    print("Delivery lead times:", calendar_lead)
    print("Lead times in days:", calendar_lead / np.timedelta64(1, "D"))

    print("\n4. TIME RESOLUTION CONVERSION")
    start_times = np.array(
        ["2026-12-01T09:00", "2026-12-01T10:30", "2026-12-01T13:15"],
        dtype="datetime64[m]",
    )
    end_times = start_times + np.array([45, 90, 30]).astype("timedelta64[m]")
    elapsed = end_times - start_times
    print("Start times:", np.datetime_as_string(start_times, unit="m"))
    print("End times:", np.datetime_as_string(end_times, unit="m"))
    print("Elapsed minutes:", elapsed / np.timedelta64(1, "m"))

    print("\n5. NAT DETECTION AND SAFE DURATION ANALYSIS")
    valid_delivery = ~np.isnat(delivery_dates)
    completed_durations = delivery_dates[valid_delivery] - order_dates[valid_delivery]
    duration_days = completed_durations / np.timedelta64(1, "D")
    print("Delivery dates:", delivery_dates)
    print("Missing-date mask:", np.isnat(delivery_dates))
    print("Completed orders:", np.count_nonzero(valid_delivery))
    print("Completed lead times:", duration_days)
    print("Mean completed lead time:", float(np.mean(duration_days)))

    print("\n6. BUSINESS-DAY CALENDAR")
    holidays = np.array(["2026-12-04", "2026-12-10"], dtype="datetime64[D]")
    calendar = np.busdaycalendar(weekmask="1111100", holidays=holidays)
    valid_business_days = np.is_busday(order_dates, busdaycal=calendar)
    business_lead = np.busday_count(
        order_dates[valid_delivery],
        delivery_dates[valid_delivery],
        busdaycal=calendar,
    )
    next_business_day = np.busday_offset(
        np.array(["2026-12-05", "2026-12-09"], dtype="datetime64[D]"),
        1,
        roll="forward",
        busdaycal=calendar,
    )
    print("Configured holidays:", holidays)
    print("Order dates are business days:", valid_business_days)
    print("Business days from order to delivery (end exclusive):", business_lead)
    print("Next business day after rolling:", next_business_day)

    print("\n7. MONTHLY SALES AGGREGATION")
    transaction_dates = np.array(
        ["2026-11-28", "2026-12-01", "2026-12-05", "2026-12-19", "2027-01-03"],
        dtype="datetime64[D]",
    )
    revenue = np.array([12000.0, 18000.0, 7500.0, 22000.0, 15000.0])
    months, inverse = np.unique(
        transaction_dates.astype("datetime64[M]"), return_inverse=True
    )
    monthly_revenue = np.bincount(inverse, weights=revenue)
    monthly_transactions = np.bincount(inverse)
    print("Reporting months:", months)
    print("Monthly transaction counts:", monthly_transactions)
    print("Monthly revenue:", monthly_revenue)

    print("\n8. DATE FILTERING AND SORTING")
    cutoff = np.datetime64("2026-12-03", "D")
    recent_mask = order_dates >= cutoff
    chronological_order = np.argsort(order_dates, kind="stable")
    print("Orders on/after cutoff:", order_dates[recent_mask])
    print("Corresponding stores:", stores[recent_mask])
    print("Chronological stores:", stores[chronological_order])

    print("\n9. DELIVERY SLA SUMMARY (5 CALENDAR DAYS)")
    promised = order_dates + np.timedelta64(5, "D")
    late = valid_delivery & (delivery_dates > promised)
    on_time = valid_delivery & ~late
    print("Promised dates (order date + 5 calendar days):", promised)
    print("Late completed orders:", int(np.count_nonzero(late)))
    print("On-time completed orders:", int(np.count_nonzero(on_time)))
    print("Pending delivery dates:", int(np.count_nonzero(~valid_delivery)))
    print(
        "SLA status:",
        np.where(~valid_delivery, "PENDING", np.where(late, "LATE", "ON_TIME")),
    )

    print("\n" + "=" * 68)
    print("ADVANCED DATE AND TIME ANALYSIS COMPLETED")
    print("=" * 68)


if __name__ == "__main__":
    main()
