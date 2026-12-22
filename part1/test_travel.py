"""Test for broken dates in travel.py.

Run from the repository folder:  python part1/test_travel.py
"""
import unittest

from travel import travel_table


def payment(number: str, time: str, longitude: str) -> dict[str, str]:
    """Build a made-up transaction on the equator with only the columns travel_table reads."""
    return {"#": number, "Customer": "Ann", "Time (GMT+7)": time, "Latitude": "0", "Longitude": longitude}


class TravelTableTest(unittest.TestCase):
    """One customer, three payments, one of them with an impossible date."""

    def test_impossible_time_is_listed_but_not_measured(self) -> None:
        """The broken row gets no distance, and the others are compared with each other."""
        rows: list[dict[str, str]] = [
            payment("1", "2020-09-01 10:00", "0"),
            payment("2", "2020-09-31 10:00", "50"),  # September has 30 days
            payment("3", "2020-09-02 10:00", "1"),
        ]
        table = {row["#"]: row for row in travel_table(rows)}
        self.assertEqual(len(table), 3)
        self.assertIsNone(table["2"]["km"])
        self.assertEqual(table["3"]["from"], "1")
        self.assertAlmostEqual(table["3"]["km"], 111.2, places=1)  # one degree on the equator


if __name__ == "__main__":
    unittest.main()
