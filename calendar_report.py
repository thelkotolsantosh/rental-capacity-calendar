"""Report rental demand on each interval between booking changes."""
import argparse
import json
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path


def quantity(value, minimum):
    if type(value) is not int or value < minimum:
        raise ValueError(f"expected an integer of at least {minimum}")
    return value


def report(data):
    stock = data["stock"]
    bookings = data["bookings"]
    if not isinstance(stock, dict) or not isinstance(bookings, list):
        raise ValueError("supply a stock object and bookings array")
    events = {item: defaultdict(int) for item in stock}
    for item, count in stock.items():
        if not item.strip():
            raise ValueError("blank stock identifier")
        quantity(count, 0)
    for row in bookings:
        item = row["item"]
        if item not in stock:
            raise ValueError(f"unknown item {item}")
        start, end = (date.fromisoformat(row[key]) for key in ("start", "end"))
        if start >= end:
            raise ValueError("end must follow start")
        units = quantity(row["units"], 1)
        events[item][start] += units
        events[item][end] -= units
    segments = []
    for item, changes in sorted(events.items()):
        days = sorted(changes)
        demand = 0
        for start, end in zip(days, days[1:]):
            demand += changes[start]
            if demand:
                segments.append(dict(item=item, start=start.isoformat(), end=end.isoformat(),
                                     booked=demand, available=stock[item] - demand))
    return segments


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("schedule", type=Path)
    args = parser.parse_args()
    try:
        segments = report(json.loads(args.schedule.read_text(encoding="utf-8")))
    except (ValueError, OSError, KeyError, TypeError) as err:
        print(f"Invalid schedule: {err}", file=sys.stderr)
        return 2
    print(json.dumps(segments, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
