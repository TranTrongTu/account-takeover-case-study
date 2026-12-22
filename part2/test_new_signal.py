"""Tests for the shared device signal in new_signal.py.

Run from the repository folder:  python part2/test_new_signal.py
"""
import unittest

from new_signal import shared_device_flags


def payment(number: str, customer: str, time: str, device: str) -> dict[str, str]:
    """Build a made-up transaction with only the columns the signal reads."""
    return {"#": number, "Customer": customer, "Time (GMT+7)": time, "Device ID": device}


class SharedDeviceTest(unittest.TestCase):
    """Two customers, one device."""

    def test_only_the_later_customer_is_flagged(self) -> None:
        """Ann uses the device twice, then Bob uses it. Only Bob's payment is flagged."""
        rows: list[dict[str, str]] = [
            # Listed out of time order on purpose.
            payment("3", "Bob", "2020-09-03 10:00", "aa:bb:cc:11:22:33"),  # lower case
            payment("1", "Ann", "2020-09-01 10:00", "AA:BB:CC:11:22:33"),
            payment("2", "Ann", "2020-09-02 10:00", "AA:BB:CC:11:22:33"),
        ]
        self.assertEqual(shared_device_flags(rows), [("3", "Ann")])

    def test_impossible_time_is_still_checked(self) -> None:
        """Bob's payment has a date that does not exist. It must not crash, and is flagged."""
        rows: list[dict[str, str]] = [
            payment("2", "Bob", "2020-09-31 10:00", "AA:BB:CC:11:22:33"),  # September has 30 days
            payment("1", "Ann", "2020-09-01 10:00", "AA:BB:CC:11:22:33"),
        ]
        self.assertEqual(shared_device_flags(rows), [("2", "Ann")])


if __name__ == "__main__":
    unittest.main()
