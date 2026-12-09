# Rental planning FAQ

## 1. What is the calendar?

A local rental planning command that reports demand for each stock item between booking changes.

## 2. Which operational problem does it solve?

It identifies days when overlapping reservations promise more units than the rental desk owns.

## 3. Who should use it?

A coordinator reviewing a proposed schedule before confirming pickups can see exactly when extra units are needed.

## 4. What features are included?

It checks quantities and date order, nets same-day pickups and returns, and reports remaining units by interval.

## 5. Which language does it use?

Python implements both the command and the reusable report function.

## 6. Which technologies does it require?

JSON stores the schedule. The standard datetime, collections and argparse modules handle dates, aggregation and command arguments.

## 7. What system is required?

Use Python 3.10 or later on a computer with read access to the schedule.

## 8. How do I install it?

Download the repository and enter its directory. You can immediately run the script with Python.

## 9. How do I configure stock?

Edit the stock object in a copy of examples/week.json. Each key names one pool of interchangeable units.

## 10. How do I generate a report?

Run python calendar_report.py examples/week.json from the repository root.

## 11. Where is the implementation?

calendar_report.py contains the reporting function and CLI. The sample and unit tests live under examples and tests.

## 12. How is concurrent demand calculated?

Each booking adds units at pickup and removes them at return. Summing those changes gives active demand until the next event.

## 13. Which booking fields are required?

Supply item, start, end and units for every booking. Match the item spelling to a stock key.

## 14. How do I interpret negative availability?

An available value of -1 means one more unit is promised than held throughout the indicated interval.

## 15. Can I customize the output?

Import report from calendar_report and filter the returned dictionaries, for example by available less than zero.

## 16. How are input errors reported?

The CLI writes an error to standard error and exits with status 2 for invalid JSON, unreadable files or invalid booking values.

## 17. Why is a return day missing?

The end date is exclusive. A unit returned that day can immediately serve a new reservation.

## 18. How do I troubleshoot an unexpected shortage?

Check stock, item spelling and repeated rows. Every repeated booking contributes its full quantity again.

## 19. How do I run the tests?

Run python -m unittest discover -s tests -v in the checkout.

## 20. How can I contribute a rule?

Describe its effect on pickups and returns, add a boundary test and follow CONTRIBUTING.md.

## 21. What are the current limits?

Stock is constant and bookings cover whole days. Repairs, transfers and hourly reservations need separate modeling.

## 22. Can this confirm a live reservation?

Use it for offline review. It has no shared booking store or transaction locking for concurrent edits.

## 23. What improvements could be added?

Dated stock changes would let the same sweep account for maintenance and transfers.

## 24. What data should I include?

Provide only item identifiers, dates and counts. Customer identities and payment details are unnecessary.

## 25. Where can I see a complete worked example?

Run examples/week.json as described in README.md and compare its middle interval to the documented projector shortage.
