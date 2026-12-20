"""Run shared_devices.sql against the transactions file, using SQLite.

Run from the repository folder:  python part1/shared_devices.py
"""
import sqlite3
from pathlib import Path

from checks import load

QUERY: Path = Path(__file__).resolve().parent / "shared_devices.sql"


def build_database(rows: list[dict[str, str]]) -> sqlite3.Connection:
    """Copy the CSV rows into a table called 'transactions'.

    The database lives in memory only, so no file is created. The table has the
    same column titles as the CSV file.
    """
    columns: list[str] = list(rows[0])
    # Titles contain spaces and symbols, so each one is wrapped in double quotes.
    names: str = ", ".join(f'"{column}"' for column in columns)
    marks: str = ", ".join("?" for _ in columns)  # one placeholder per column

    connection = sqlite3.connect(":memory:")
    connection.execute(f"CREATE TABLE transactions ({names})")
    connection.executemany(
        f"INSERT INTO transactions VALUES ({marks})",
        [[row[column] for column in columns] for row in rows],
    )
    return connection


def shared_devices(rows: list[dict[str, str]]) -> list[tuple[str, int, str, str]]:
    """Return (device, number of customers, names, transaction numbers) per shared device."""
    connection = build_database(rows)
    result = connection.execute(QUERY.read_text(encoding="utf-8")).fetchall()
    connection.close()
    return result


def main() -> None:
    """Print every device that more than one customer used."""
    for device, count, names, numbers in shared_devices(load()):
        print(f"{device}\n  used by {count} customers: {names}\n  transactions: {numbers}")


if __name__ == "__main__":
    main()
