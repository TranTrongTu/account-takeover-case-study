"""New fraud signal: a device that another customer has already used.

Neither rule A nor rule B looks across customers: rule B only asks whether a
device is new for this customer.

Run from the repository folder:  python part2/new_signal.py
"""
import sys
from pathlib import Path

# The loader and the checks live in part1, so that folder is added to the search path.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "part1"))

from checks import is_device_id, load
from travel import sort_time


def shared_device_flags(rows: list[dict[str, str]]) -> list[tuple[str, str]]:
    """Flag payments made with a device that another customer used earlier.

    Each payment is compared only with payments before it in time, because a
    real system cannot know the future. So the first customer seen on a device
    is not flagged. A payment with an impossible time is checked last, so it can
    still be flagged and reach an analyst.

    Args:
        rows: one dictionary per transaction, keyed by column title.

    Returns:
        (transaction number, the other customers) for each flagged payment,
        in time order.
    """
    users: dict[str, set[str]] = {}  # device -> customers who have used it so far
    flags: list[tuple[str, str]] = []

    for row in sorted(rows, key=lambda r: sort_time(r["Time (GMT+7)"])):
        if not is_device_id(row["Device ID"]):  # a broken ID links nobody
            continue
        device: str = row["Device ID"].upper()  # aa:bb and AA:BB are the same device
        seen: set[str] = users.setdefault(device, set())

        others: set[str] = seen - {row["Customer"]}
        if others:
            flags.append((row["#"], ", ".join(sorted(others))))
        seen.add(row["Customer"])
    return flags


def main() -> None:
    """Print every flagged transaction."""
    for number, others in shared_device_flags(load()):
        print(f"#{number}: device already used by {others}")


if __name__ == "__main__":
    main()
