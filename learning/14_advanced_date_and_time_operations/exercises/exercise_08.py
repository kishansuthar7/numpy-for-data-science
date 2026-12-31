"""Exercise 08: Build a retail delivery and SLA analysis pipeline."""

import numpy as np


def main() -> None:
    order_dates = np.array(
        ["2026-12-01", "2026-12-03", "2026-12-05", "2026-12-07", "2026-12-08"],
        dtype="datetime64[D]",
    )
    delivery_dates = np.array(
        ["2026-12-04", "2026-12-10", "2026-12-11", "NaT", "2026-12-12"],
        dtype="datetime64[D]",
    )
    holidays = np.array(["2026-12-04", "2026-12-10"], dtype="datetime64[D]")
    calendar = np.busdaycalendar(weekmask="1111100", holidays=holidays)

    completed = ~np.isnat(delivery_dates)
    calendar_days = (
        delivery_dates[completed] - order_dates[completed]
    ) / np.timedelta64(1, "D")
    business_days = np.busday_count(
        order_dates[completed],
        delivery_dates[completed],
        busdaycal=calendar,
    )
    promised = order_dates + np.timedelta64(5, "D")
    late = completed & (delivery_dates > promised)
    statuses = np.where(~completed, "PENDING", np.where(late, "LATE", "ON_TIME"))

    print("EXERCISE 08: RETAIL DELIVERY SLA PIPELINE")
    print("Promised delivery dates:", promised)
    print("SLA statuses:", statuses)
    print("Completed calendar lead times:", calendar_days)
    print("Completed business lead times:", business_days)
    print("Average calendar lead time:", float(np.mean(calendar_days)))
    print("Late orders:", int(np.count_nonzero(late)))
    print("Pending orders:", int(np.count_nonzero(~completed)))
    print("Retail delivery SLA pipeline completed")


if __name__ == "__main__":
    main()
