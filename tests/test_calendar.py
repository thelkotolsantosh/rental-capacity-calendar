import unittest
from calendar_report import report


def booking(start, end, units=1):
    return dict(item="chair", start=f"2026-12-{start}", end=f"2026-12-{end}", units=units)


def run(*rows):
    return report(dict(stock={"chair": 2}, bookings=list(rows)))


class CalendarTests(unittest.TestCase):
    def test_overlap(self):
        rows = run(booking(10, 14, 2), booking(12, 15, 2))
        self.assertEqual([r["available"] for r in rows], [0, -2, 0])

    def test_handoff(self):
        rows = run(booking(10, 12), booking(12, 15))
        self.assertEqual([r["booked"] for r in rows], [1, 1])

    def test_gap(self):
        self.assertEqual(len(run(booking(10, 12), booking(14, 15))), 2)

    def test_empty(self):
        self.assertEqual(run(), [])

    def test_invalid_period(self):
        with self.assertRaises(ValueError):
            run(booking(12, 12))

    def test_invalid_units(self):
        for units in [False, 0, -1, 1.5]:
            with self.subTest(units=units), self.assertRaises(ValueError):
                run(booking(10, 12, units))
