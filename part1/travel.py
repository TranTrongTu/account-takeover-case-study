"""For each customer, compare every transaction with the one before it.

Prints the distance, the time between them and the implied speed: how fast one
person would have to travel to make both payments.

Run from the repository folder:  python part1/travel.py
"""
import math
from datetime import datetime

from checks import is_latitude, is_longitude, is_time, load

EARTH_RADIUS_KM: float = 6371.0  # average radius of the Earth
# Assumption: a trip faster than 900 km/h on average is not realistic.
# Passenger jets cruise at about 850-930 km/h. A tailwind can briefly push them
# faster, but a real trip also includes airports, boarding and often a connection,
# so its door-to-door average is well below this. This is an estimate, not a
# physical limit, so a flagged pair is "too fast", not "impossible".
PLANE_KMH: float = 900.0


def distance_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Return the distance in km between two points on the Earth's surface.

    Uses the haversine formula, which measures along the curve of the Earth,
    not in a straight line through it.
    """
    # The formula works in radians, not degrees.
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    d_phi: float = math.radians(lat2 - lat1)
    d_lambda: float = math.radians(lon2 - lon1)
    a: float = math.sin(d_phi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2
    return 2 * EARTH_RADIUS_KM * math.asin(math.sqrt(a))


def parse_time(text: str) -> datetime:
    """Turn a time such as '2020-09-02 18:43' into a datetime."""
    return datetime.strptime(text, "%Y-%m-%d %H:%M")


def sort_time(text: str) -> datetime:
    """Return the time to sort by. An impossible time goes last: its real place is unknown."""
    return parse_time(text) if is_time(text) else datetime.max


def has_valid_position(row: dict[str, str]) -> bool:
    """True if both latitude and longitude are possible values."""
    return is_latitude(row["Latitude"]) and is_longitude(row["Longitude"])


def travel_table(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    """Compare each transaction with the customer's previous one.

    The previous one is the customer's latest earlier transaction with a valid
    position and time. A transaction where one of these is impossible gets no distance.

    Returns:
        One dictionary per transaction, ordered by customer and then by time, with
        the keys: #, customer, time, from (number of the previous transaction),
        km, hours, kmh, too_fast (True if faster than PLANE_KMH) and first
        (True for the customer's earliest transaction).
    """
    ordered = sorted(rows, key=lambda r: (r["Customer"], sort_time(r["Time (GMT+7)"])))
    last_valid: dict[str, dict[str, str]] = {}  # customer -> latest row we can measure from
    table: list[dict[str, object]] = []
    seen: set[str] = set()  # customers met so far

    for row in ordered:
        customer: str = row["Customer"]
        result: dict[str, object] = {
            "#": row["#"], "customer": customer, "time": row["Time (GMT+7)"],
            "from": None, "km": None, "hours": None, "kmh": None, "too_fast": False,
            "first": customer not in seen,  # True for the customer's earliest transaction
        }
        seen.add(customer)
        previous = last_valid.get(customer) # customer's last row with a real position and time
        usable: bool = has_valid_position(row) and is_time(row["Time (GMT+7)"])

        if usable and previous is not None: # (A) can we measure?
            km: float = distance_km(float(previous["Latitude"]), float(previous["Longitude"]),
                                    float(row["Latitude"]), float(row["Longitude"]))
            hours: float = (parse_time(row["Time (GMT+7)"]) - parse_time(previous["Time (GMT+7)"])).total_seconds() / 3600
            # Two payments at the same minute in different places: speed is infinite.
            kmh: float = km / hours if hours > 0 else (math.inf if km > 0 else 0.0)
            result.update({"from": previous["#"], "km": km, "hours": hours, "kmh": kmh, "too_fast": kmh > PLANE_KMH})

        if usable: # (B) should this row be remembered?
            last_valid[customer] = row
        table.append(result) # (C) every row is still listed
    return table


def main() -> None:
    """Print the travel table, one block per customer."""
    current: str = ""
    for r in travel_table(load()):
        if r["customer"] != current:  # start a new block for each customer
            current = str(r["customer"])
            print(f"\n{current}\n  #   time              from        km     hours      km/h")
        if r["km"] is None:
            # The time is impossible, it is the customer's first transaction, or the position is impossible.
            if not is_time(str(r["time"])):
                reason: str = "impossible time, skipped"
            else:
                reason = "first transaction" if r["first"] else "impossible position, skipped"
            print(f"  {r['#']:<3} {r['time']}   ({reason})")
        else:
            flag: str = "  TOO FAST" if r["too_fast"] else ""
            print(f"  {r['#']:<3} {r['time']}   #{r['from']:<3} {r['km']:>8.0f} {r['hours']:>9.1f} {r['kmh']:>9.0f}{flag}")


if __name__ == "__main__":
    main()
