# Rental Capacity Calendar

A rental coordinator can check whether simultaneous bookings exceed the number of interchangeable units on hand. The command produces a chronological capacity report for each item. Negative availability gives the number of additional units needed.

## Install and run

Clone or download the repository and enter its directory. Use Python 3.10 or later. Everything runs locally using the standard library, with no installation step or credentials.

    python calendar_report.py examples/week.json
    python -m unittest discover -s tests -v

The example has three projectors and two reservations for two units each. From December 12 through December 13 four are booked, leaving a shortage of one.

## Input and output

Set stock to an object mapping item identifiers to nonnegative integer counts. Supply bookings as an array with item, start, end and positive integer units. Use ISO calendar dates. Pickup day is included and return day is excluded. Each input row represents a separate booking. Output is a JSON array with item, start, end, booked and signed available units. Idle periods are omitted. A shortage is a valid report. Invalid input exits with status 2.

## Implementation and scope

calendar_report.py groups signed quantity changes by item and date, sorts each item's change dates, then accumulates demand between adjacent dates. Simultaneous returns and pickups take effect together. Work scales with bookings and sorting distinct change dates. examples/ contains synthetic input and tests/ exercises interval rules.

The report assumes fixed stock, whole days and interchangeable units within each item. A future extension could support stock transfers. It reads the entire schedule into memory, so use trusted files sized for the local machine and omit customer details. See faq.md for operations, CONTRIBUTING.md for changes and LICENSE for the license terms.
