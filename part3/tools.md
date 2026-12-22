# Question 3: the tools

All five tools only read data. None of them can block a device, close an account or contact a customer, so the agent can recommend these actions but never carry them out.

| Tool | Input | Returns | Mistake in the summary it would have prevented |
|---|---|---|---|
| `get_case_data` | Transaction number | The transaction (with its time zone), the customer profile (including known disputes), the customer's other transactions | "IP 156.33.242.9": it returns 156.33.242.12 for #20. "A history of chargebacks": it returns only one dispute, #20 |
| `check_data_quality` | A transaction | Every impossible value and the rule it breaks | None, because #20 has no broken value. It is needed for cases like Thao's #7 (impossible latitude) and #9 (impossible IP) |
| `travel_check` | Two transactions of one customer | Distance in km, hours between them, km/h, too fast or not, which row is trusted | The missing evidence that #20 to #21 is 13,345 km in 11.4 hours (1,169 km/h) |
| `compare_with_usual` | A transaction | Usual device or not, distance from home, local time at the position, the customer's usual hours and how many payments they are based on | "8:50 PM local time, an unusual hour": it returns 9:50 AM, and only two genuine payments to compare with |
| `graph_neighbourhood` | A device, IP or position, and a time window | Other customers and transactions that used it, and how strong each link is | "Never been seen on any account before": it returns Thao's #2 and #8 and Lan's #17 to #19 |

## Mistakes that no tool prevents

Tools give the agent correct facts, but they do not control what the agent does with them. Five things can still go wrong.

| What can still go wrong | Example from the case | What catches it |
|---|---|---|
| The agent invents something no tool covers | "A known VPN address": no tool returns whether an IP is a VPN | The grounding check |
| It leaves out something a tool returned | The three tiny payments #17 to #19 are in Lan's history, but the summary never mentions them | Code compares the list of strong clues with the draft and sends it back if one is missing |
| It draws a wrong conclusion from a correct number | "#20 to #21 is too fast, so #21 is fraud", although #21 is Lan's genuine payment | A trusted row, the fixed rules, then the analyst |
| It recommends a harmful action | Closing the victim's account | Only a person can act |
| The data itself is false | A fraudster fakes the GPS position or the device ID | Nothing catches this for certain |

The wrong conclusion is the hardest to notice, because the sentence cites a real tool result. A trip that is too fast only shows that one person did not make both payments. It does not show which payment is fraud. So I compare with a row I already trust, not just with the row before it. To start, a row is trusted if it used the customer's usual device near home. For Lan these are #16 and #21, which makes #20 the suspicious one.

I use three layers against wrong conclusions. First, `travel_check` says which of the two rows is the trusted one, so the model has less to work out. Second, code sets the verdict from the tool results. If the model disagrees with that verdict, the case goes to a human with both opinions, because forcing the model to agree would hide what the rules miss. Third, the analyst sees the tool result next to each sentence. The analyst comes last because a summary with 95% confidence is easy to accept without checking.

False data is different, because the analyst sees the same false position as the agent. The best protection is to ask for clues from different sources and to contact the customer.

## Why the agent never does distance or time maths itself

A language model produces the text that is most likely to come next. It does not calculate step by step like a program, so it can give a wrong number in a confident sentence, and a different number the next time.

The summary shows how easily this happens. Turning 20:50 in Vietnam into local time means knowing that the difference is 11 hours in September but 12 hours in winter, because of daylight saving time. The agent skipped the conversion and called 20:50 the local time. Distance is harder still, because it follows the curve of the Earth and needs the haversine formula.

One wrong number can also change the verdict. If the distance or the hours are wrong, an impossible trip can look possible, or an innocent customer can look like a fraudster.

A tool is ordinary code. It gives the same answer every time, it can be covered by unit tests, and an analyst can run it again to check the result. So the tools calculate, and the model explains what the numbers mean.
