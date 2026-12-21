# Verdicts: Minh (transactions 11 to 15)

Minh lives in Ho Chi Minh City, travels abroad for work, uses a company VPN and has not complained of fraud. The bank's rule froze the card on 12 September. All five transactions use the usual device, `3C:22:FB:10:4A:91`.

## What the confidence means

Confidence is my own judgement of how likely the verdict is correct. It is not a probability calculated from data, because this case has no labelled examples to calibrate it on. It depends on how many independent clues agree and how strong they are, not on the amount of money.

| Confidence | Meaning |
|---|---|
| 90 to 95% | Several independent clues agree, and little speaks against the verdict |
| 75 to 85% | One strong clue or several weaker ones, with some doubt left |
| 60 to 70% | The verdict is more likely than not, but one clue clearly points the other way |
| 50 to 55% | The clues conflict, and new information could easily change the verdict |

## Verdicts

| # | Amount (VND) | Verdict | Confidence | Main evidence |
|---|---|---|---|---|
| 11 | 350,000 | Legit | 95% | Usual device, position in Ho Chi Minh City |
| 12 | 1,800,000 | Legit | 90% | Usual device; Singapore, 1,089 km from row 11 in 11.9 hours |
| 13 | 4,500,000 | Legit | 90% | Usual device; Tokyo, 5,298 km from row 12 in 10.4 hours (509 km/h, possible by plane) |
| 14 | 600,000 | Legit | 95% | Usual device, back home 5.6 days later |
| 15 | 260,000 | Legit | 70% | Usual device, at home, small amount; unusual IP, see below |

## Row 15

The IP `173.166.164.121` appears nowhere else for Minh, and it is also on Thao's row 4, which I judge as fraud. A company VPN might explain it, but the data does not show that. One shared IP is weak evidence against a usual device and a home position, so I keep the verdict legit at 70% confidence.

## Was the bank right to freeze the card?

No. The freeze was not sensible on this evidence: one odd IP on a small payment, with the usual device, at home. The bank should have asked Minh to confirm the payment first. I would freeze before asking only when the evidence is strong, for example a shared device and tiny test payments followed by a large one, as in Lan's case.

## Limits

- The case does not say what the bank's rule checks. The bank may also have information that is not in this data.
