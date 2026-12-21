# Verdicts: Thao (transactions 1 to 10)

Thao lives in Ho Chi Minh City, uses device `F4:5C:89:A3:03:A7` and reported many unknown transactions in September, without saying which ones.

## Verdicts

Distances are measured from row 1, the only clearly normal transaction.

| # | Amount (VND) | Verdict | Confidence | Main evidence |
|---|---|---|---|---|
| 1 | 1,000,000 | Legit | High | Usual device, position in Ho Chi Minh City |
| 2 | 2,000,000 | Fraud | High | Device `A8:20:66:58:8D:41`, also used on Lan's account; 1,119 km from row 1 |
| 3 | 3,000,000 | Fraud | High | Unknown device `BC:3D:85:22:19:BC`; 14,479 km from row 1 |
| 4 | 3,000,000 | Fraud | High | Unknown device; 8,201 km from row 1; same IP as Minh's row 15 |
| 5 | 3,000,000 | Fraud | High | Unknown device; 14,479 km from row 1, the same position as Lan's fraud rows |
| 6 | 3,200,000 | Fraud | High | Unknown device; position in the open ocean, 13,643 km from row 1 |
| 7 | 3,500,000 | Fraud | High | Unknown device; latitude is impossible (data error), so no distance |
| 8 | 2,000,000 | Fraud | High | Device `A8:20:66:58:8D:41`, also used on Lan's account; 14,479 km from row 1 |
| 9 | 5,000,000 | Legit | Low | Position 0.1 km from row 1; see below |
| 10 | 2,500,000 | Fraud | High | Same unknown device as row 3; 6,710 km from row 1 |

## How I reasoned

**Speed is not evidence against these rows.** Measured from row 1, every distance could be travelled in the days that passed. The verdicts rest on the device, position, amount and IP address.

**Row 9 is not fraud, in my judgement.** The position is at home. The "too fast" result comes from comparing it with row 8, which is fraud, so it only shows that rows 8 and 9 were not made by the same person. Confidence is low, because the device is new, the amount is five times row 1 and the IP address is invalid.

**Devices.** Apart from the usual one and `A8:20:66:58:8D:41`, six devices appear on this account. With row 9 legit, one of them would be a new device of Thao's.

## Links to other cases

- `A8:20:66:58:8D:41` made rows 2 and 8 here and Lan's rows 17 to 20. This is the strongest link.
- Rows 2, 5, 8 and 10 have IP addresses starting `156.33`, like Lan's fraud rows. This is a weaker link.
- Rows 4 and 15 (Minh) share the IP `173.166.164.121`. This is a weak link on its own.

## Limits

- Thao did not say which transactions are unknown.
- Row 9's IP (`156.33.341.9`) is invalid, but it also starts `156.33`. This counts against calling row 9 legit.
- A device ID and a GPS position can both be faked.
