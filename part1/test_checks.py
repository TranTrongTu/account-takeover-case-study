"""Tests for the data checks in checks.py.

Run from the repository folder:  python part1/test_checks.py

When every test passes, it prints:

    3 tests run, 0 failed

When a test fails, it prints the test, the column and the reason. For example,
if the longitude limit in checks.py is wrongly changed from 180 to 200:

    FAIL: test_each_impossible_value_is_flagged (column='Longitude')
      why: AssertionError: Longitude '-180.1' should be the only problem, but got []
    3 tests run, 1 failed

"""
import sys
import unittest

from checks import find_problems

# A made-up row where every value is valid. Latitude, longitude and the IP
# sit exactly on their limits, to show that the limits themselves are allowed.
GOOD: dict[str, str] = {
    "#": "1",
    "Customer": "Test",
    "Time (GMT+7)": "2020-09-01 12:00",
    "Amount (VND)": "1,000,000",
    "Vendor": "Shop",
    "Latitude": "90",
    "Longitude": "-180",
    "IP address": "255.255.255.0",
    "Device ID": "AA:BB:CC:11:22:33",
}


class FindProblemsTest(unittest.TestCase):
    """Each test gives find_problems some rows and checks what it reports."""

    longMessage = False  # on failure, show only our own message, not the long list diff

    def test_values_on_the_limits_are_valid(self) -> None:
        """A correct row produces no problems."""
        found = find_problems([GOOD])
        self.assertEqual(found, [], f"a correct row should pass, but got {found}")

    def test_each_impossible_value_is_flagged(self) -> None:
        """Break one column at a time. Only that column must be reported."""
        bad_values: dict[str, str] = {
            "Time (GMT+7)": "2020-09-31 12:00",  # September has 30 days
            "Amount (VND)": "0",
            "Vendor": "",  # empty
            "Latitude": "90.1",
            "Longitude": "-180.1",
            "IP address": "300.1.1.1",
            "Device ID": "GG:BB:CC:11:22:33",  # G is not allowed
        }
        for column, value in bad_values.items():
            with self.subTest(column=column):
                row: dict[str, str] = {**GOOD, column: value}  # copy with one change
                found = find_problems([row])
                why: str = f"{column} {value!r} should be the only problem, but got {found}"
                self.assertEqual(found, [("1", column, value)], why)

    def test_repeated_number_is_flagged(self) -> None:
        """Two rows with the same transaction number are a problem."""
        found = find_problems([GOOD, GOOD])
        self.assertEqual(found, [("1", "#", "1")], f"a repeated number should be flagged, but got {found}")


def main() -> None:
    """Run the tests and print a short report: which test failed, and why."""
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(FindProblemsTest)
    result = unittest.TestResult()  # collects the outcomes without printing anything
    suite.run(result)

    failed = result.failures + result.errors  # wrong answers, then crashes
    for test, trace in failed:
        name: str = test.id().split("FindProblemsTest.")[-1]  # drop the file and class names
        reason: str = trace.strip().splitlines()[-1]  # the last line says what went wrong
        print(f"FAIL: {name}\n  why: {reason}")
    print(f"{result.testsRun} tests run, {len(failed)} failed")
    sys.exit(1 if failed else 0)  # a non-zero exit code tells other tools it failed


if __name__ == "__main__":
    main()
