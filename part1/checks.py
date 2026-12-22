"""Find values in transactions.csv that cannot be real.

An invalid value means the record is broken.

Run from the repository folder:  python part1/checks.py
"""
import csv
import ipaddress
import re
from collections.abc import Callable
from datetime import datetime
from pathlib import Path

# The CSV file is found relative to this script, so it works from any folder.
DATA: Path = Path(__file__).resolve().parent.parent / "data" / "transactions.csv"

# A device ID has one of two shapes. Both use only the characters 0-9 and A-F.
# MAC address, for example AA:BB:CC:11:22:33
MAC: re.Pattern[str] = re.compile(r"[0-9A-F]{2}(:[0-9A-F]{2}){5}", re.IGNORECASE)
# UUID, groups of 8-4-4-4-12 characters
UUID: re.Pattern[str] = re.compile(r"[0-9A-F]{8}(-[0-9A-F]{4}){3}-[0-9A-F]{12}", re.IGNORECASE)


def in_range(text: str, limit: float) -> bool:
    """Check that text is a number between -limit and +limit (limits included).

    Args:
        text: the value as written in the CSV file.
        limit: the largest allowed distance from zero.

    Returns:
        False if text is not a number or is outside the range.
    """
    try:
        return -limit <= float(text) <= limit
    except ValueError:  # float() cannot read the text as a number
        return False


def is_latitude(text: str) -> bool:
    """Check a latitude: -90 (South Pole) to 90 (North Pole)."""
    return in_range(text, 90)


def is_longitude(text: str) -> bool:
    """Check a longitude: -180 to 180."""
    return in_range(text, 180)


def is_ip(text: str) -> bool:
    """Check that text is a real IPv4 or IPv6 address."""
    try:
        ipaddress.ip_address(text)
        return True
    except ValueError:  # for example, an IPv4 part above 255
        return False


def is_time(text: str) -> bool:
    """Check that text is a real date and time, such as 2020-09-02 18:43."""
    try:
        datetime.strptime(text, "%Y-%m-%d %H:%M")
        return True
    except ValueError:  # wrong format, or a date like 31 September
        return False


def is_amount(text: str) -> bool:
    """Check that text is a whole number above 0, with or without commas."""
    digits: str = text.replace(",", "")
    return digits.isdecimal() and int(digits) > 0


def is_device_id(text: str) -> bool:
    """Check that text is shaped like a MAC address or a UUID."""
    return bool(MAC.fullmatch(text) or UUID.fullmatch(text))


# Which function checks which column. Columns not listed here only must not be empty.
RULES: dict[str, Callable[[str], bool]] = {
    "Time (GMT+7)": is_time,
    "Amount (VND)": is_amount,
    "Latitude": is_latitude,
    "Longitude": is_longitude,
    "IP address": is_ip,
    "Device ID": is_device_id,
}


def find_problems(rows: list[dict[str, str]]) -> list[tuple[str, str, str]]:
    """Apply every rule to every row.

    Args:
        rows: one dictionary per transaction, keyed by column title.

    Returns:
        One (transaction number, column, value) entry for each invalid value.
        An empty list means all rows passed.
    """
    problems: list[tuple[str, str, str]] = []
    seen: set[str] = set()  # transaction numbers read so far
    for row in rows:
        number: str = row["#"]
        if number in seen:  # the same number appears twice
            problems.append((number, "#", number))
        seen.add(number)

        for column, value in row.items():
            rule = RULES.get(column)  # None if the column has no rule
            if not value or (rule and not rule(value)):
                problems.append((number, column, value))
    return problems


def load(path: Path = DATA) -> list[dict[str, str]]:
    """Read the CSV file into a list of rows. Every value stays a string."""
    # The encoding is given explicitly because Windows may use another one.
    # utf-8-sig also ignores the hidden mark that Excel puts at the start of a file.
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, restval=""))  # a missing column becomes an empty value


def main() -> None:
    """Print every invalid value in the transactions file."""
    for number, column, value in find_problems(load()):
        print(f"#{number}: invalid {column}: {value!r}")


if __name__ == "__main__":
    main()
