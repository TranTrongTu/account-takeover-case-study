# Part 2, question 2: a new signal

## The signal

Flag a payment when its device has already been used by another customer. The function is `shared_device_flags` in `new_signal.py`. It reads the transactions in time order and compares each one only with earlier ones, because a real system cannot know the future. Device IDs are compared in upper case, and invalid IDs are ignored.

## Why this signal

I first thought about travel speed, and about combining several features into one score. I still think a combined score is the better system in the long run. The question asks for one signal, so I chose the one that gave the strongest evidence in Part 1.

Neither candidate rule looks across customers. Rule B asks whether a device is new for this customer, and rule A does not look at devices at all. Lan's three small payments (#17 to #19) show the gap: rule B cannot flag them, because they are not above three times the average amount.

## What it finds on the case data

It flags #8, #17, #18, #19 and #20. I judge all five as fraud. It misses the other seven payments I judge as fraud (#2 to #7 and #10). Row #2 is the first use of the shared device, so at that moment there was nothing to compare it with. The signal always misses the first victim.

This is only 21 rows chosen for a case study, so it says nothing about precision or recall in real traffic. Before using it, I would run it on last month's data and count the flags per day against the limit of 300 reviews.

## When it would flag an innocent customer

A family may share one phone or computer, colleagues may share a work computer, and a second-hand phone keeps its ID with a new owner. For this reason a flag should send the payment to an analyst and not block it. It becomes much stronger together with a second clue, such as a distant position or several tiny payments in a few minutes.

## How a fraud ring would adapt

The ring would use a new or faked device ID for each victim, and the signal would then find nothing. Thao's account already shows several devices that appear only once. I would not rely on this signal alone: IP ranges, repeated positions and travel speed should be checked too. Device IDs can also change for innocent reasons, since modern phones often randomise their network (MAC) address, so it matters how the company builds the ID.

## A weakness and two possible fixes

Once two customers share a device, every later payment from it is flagged, including the real owner's. If a thief uses Ann's phone once to pay from Bob's account, Ann's own later payments are flagged from then on. A family sharing a tablet would raise flags all the time and could use up the 300 reviews.

Two fixes are possible: look back only over a limited period, such as 30 days, or stop flagging a customer on a device after an analyst has cleared it. The code does neither yet.
