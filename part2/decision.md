# Part 2, question 1: which rule to deploy

## The numbers

GeoTech sees 50,000 transactions a day, about 200 of them confirmed fraud, and analysts can review 300 a day.

| Rule | Flags per day | Confirmed fraud among them | Precision | Recall |
|---|---|---|---|---|
| A: IP country differs from GPS country | 1,500 | 150 | 10% | 75% |
| B: new device + first purchase at vendor + amount above 3× average | 250 | 90 | 36% | 45% |

- **Precision:** of the flagged transactions, the share that is fraud.
- **Recall:** of all fraud, the share the rule flags.

## Review capacity decides it

Analysts can only check 300 flags a day.

| Option | Reviews used | Fraud found per day | Precision | Recall |
|---|---|---|---|---|
| A alone (300 of its 1,500 flags) | 300 | about 30 | about 10% | about 15% |
| B alone | 250 | 90 | 36% | 45% |
| B first, then 50 of A's other flags | 300 | about 95 | about 32% | about 48% |

On paper, A's recall is 75%, but nobody can review 1,500 flags, so in practice it finds about 30 frauds.

## Decision: both, in order

1. Review all of B's flags.
2. Use the 50 reviews left for A's flags that B did not raise, starting with those that also trigger other warnings from Part 1, such as a device used by other customers or travel that is too fast.

B carries the decision. A adds a little, and only if its flags outside B are still about 10% fraud. Later, the warnings could be combined into one risk score, reviewing the 300 highest each day.

## Assumptions

1. **"Confirmed fraud" means fraud that a customer reported.** A report is strong evidence, not proof. A transaction nobody reported is unlabelled, not proven legit.
2. Last month's data represents the coming months.
3. 300 reviews a day is a hard limit, and every review takes the same effort.
4. A flag sends the transaction to a human; it does not block it automatically.
5. Every fraud counts the same, whatever the amount.
6. The overlap between A and B is unknown. A's flags outside B are assumed to be about 10% fraud.

## Why customer reports can mislead

A customer report can be missing, wrong, vague or late, so 200 a day and both measures are only estimates:

- **Missing reports:** some fraud is never reported. A rule that flags it is counted as raising a false alarm, so precision looks too low. Recall could be wrong in either direction: too high if the rules miss the unreported fraud, too low if they catch it often.
- **Wrong reports:** a customer may forget a purchase, not recognise the shop name or falsely claim a refund. Legit payments are then counted as fraud, which can make precision look too high.
- **Vague reports:** a report may not say which transactions are unknown.
- **Late reports:** disputes for last month may still be arriving.
- **Bias:** fraud that customers notice, such as large payments, is reported more often than tiny payments, so the rules are tested mostly on that kind.

Part 1 shows each problem:

- Lan disputed only #20. The three small payments before it (#17 to #19) are fraud but would not be counted.
- Thao reported "a huge amount" without naming transactions, so her fraud may never be labelled one by one.
- Minh's card was frozen though he did not complain. Without a check, a false alarm like this looks like a success.

**What I would change:** investigate a small random sample of transactions that were neither disputed nor flagged, to measure how much fraud the reports and rules miss.

## Information that could change the decision

First, the overlap between A and B is unknown. If every one of B's flags were also an A flag, A's other flags would be only about 5% fraud, so the 50 spare reviews would find about 2 frauds instead of 5.

Second, the case gives no amounts. If the frauds found through A were much larger than B's, A could protect more money despite finding fewer.

Third, false alarms have a cost. If a flag freezes a card, as happened to Minh, an innocent customer suffers, so I would ask the customer to confirm first unless the evidence is strong.

Fourth, B may raise more than 300 flags on a busy day. Its flags would then need ranking, for example by amount.

Fifth, the labels come from customer reports, which can be missing or wrong, so even the comparison between A and B could change. Checking a small random sample of unreported, unflagged transactions would show how much is missed, although it uses review time and needs months to show much.
