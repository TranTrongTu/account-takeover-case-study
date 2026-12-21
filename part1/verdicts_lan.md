# Verdicts: Lan (transactions 16 to 21)

Lan lives in Hanoi, uses device `D8:BB:2C:71:0E:5A` and disputed only transaction #20.

## Verdicts

| # | Amount (VND) | Verdict | Confidence | Main evidence |
|---|---|---|---|---|
| 16 | 85,000 | Legit | High | Usual device, position in Hanoi, small amount |
| 17 | 10,000 | Fraud | Medium | Device `A8:20:66:58:8D:41`, also on Thao's account; 13,345 km from row 16 |
| 18 | 10,000 | Fraud | Medium | Same device, 2 minutes after row 17 |
| 19 | 20,000 | Fraud | Medium | Same device, last tiny payment before the large one |
| 20 | 4,800,000 | Fraud | High | Disputed; same device and position; 56 times the amount of row 16 |
| 21 | 55,000 | Legit | High | Usual device, same position as row 16 (0 km) |

## How I reasoned

**Measure from a row I trust.** A speed measured from a fraud row can make a genuine payment look suspicious. So I compare with the nearest row that is not fraud:

- Row 21 against row 16: 0 km. Nothing unusual.
- Rows 17 to 20 against row 16: 13,345 km in about 12 days. A person could make this trip, so **speed is not evidence against these rows**.
- Row 20 to row 21 (13,345 km in 11.4 hours, 1,169 km/h) still shows that one person could not have made both.

**Give distances as numbers.** I write "13,345 km from row 16", not "very far".

**Count new devices after removing the known fraud device.** Lan then has no new device at all: every other transaction uses the usual one.

**Rows 17 to 19 are only Medium confidence** because the amounts are small.

**Rows 17 to 19 were not disputed.** Tiny amounts are easy to miss, and three of them right before a large payment fit card testing (checking that an account works before spending more).

## Links to other cases

- `A8:20:66:58:8D:41` also made Thao's rows 2 and 8. This is the strongest link.
- The IP addresses of rows 17 to 20 (`156.33.242.11`, `.12`) are next to the one in Thao's row 8 (`156.33.242.9`). This is a weaker link.

## Limits

- A device ID and a GPS position can both be faked.
- The data cannot show whether Lan and Thao know each other or share a device.
