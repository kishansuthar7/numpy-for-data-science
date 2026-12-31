"""Exercise 06: Work with business days, holidays, and offsets."""

import numpy as np


def main() -> None:
    holidays = np.array(
        ["2026-12-25", "2026-12-31"],
        dtype="datetime64[D]",
    )
    calendar = np.busdaycalendar(weekmask="1111100", holidays=holidays)
    dates = np.array(
        ["2026-12-24", "2026-12-25", "2026-12-26", "2026-12-28"],
        dtype="datetime64[D]",
    )
    business_mask = np.is_busday(dates, busdaycal=calendar)
    counts = np.busday_count(
        np.array(["2026-12-24", "2026-12-28"], dtype="datetime64[D]"),
        np.array(["2026-12-30", "2027-01-05"], dtype="datetime64[D]"),
        busdaycal=calendar,
    )
    offsets = np.busday_offset(dates, 1, roll="forward", busdaycal=calendar)

    print("EXERCISE 06: BUSINESS-DAY CALENDAR")
    print("Dates:", dates)
    print("Business-day mask:", business_mask)
    print("Business-day counts (end exclusive):", counts)
    print("One business day after roll-forward:", offsets)
    print("Business-day calculations completed")


if __name__ == "__main__":
    main()
