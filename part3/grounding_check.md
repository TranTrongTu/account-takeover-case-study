# Question 4: the grounding check

Grounding means that every claim can be traced to a tool result. The check is code, not a second language model, because a second model could make the same kind of mistake.

## How it works

The agent does not hand in free text only. For each sentence it also gives the clue ID, the transaction, the tool, the field and the value it relies on, for example:

```json
{
  "sentence": "The device was also used on Thao's account.",
  "clue": "B",
  "transaction": 20,
  "tool": "graph_neighbourhood",
  "field": "other_customers",
  "value": ["Thao"]
}
```

The code then checks five things:

1. Every sentence cites a tool result that exists in the case record.
2. The value is the same as the stored value, and it belongs to the transaction the sentence is about.
3. Every number, time, IP address and device ID in the sentence also appears in the cited result. This stops a correct citation from hiding a wrong sentence.
4. The draft mentions every clue the tools found, strong or weak. This stops the agent from leaving out evidence, even when each sentence it wrote is true. Each clue has an ID, and each sentence cites the ID of the clue it uses. The code compares the two lists: an ID that no sentence cites is a missing clue.
5. The recommended action is on a list of allowed actions.

If one check fails, the draft goes back with the reason. After two failed rewrites, the case goes to a human.

## What it would flag in the original summary

To test the design, I walk the original summary through the check. "Flagged" means the check found a problem and the draft goes back to the agent. In question 1 I found these mistakes by hand; here the code would find them before an analyst reads the summary.

| Part of the summary | Result | Reason |
|---|---|---|
| "Verdict: FRAUD" | Not checked here | A verdict is a conclusion, not a fact. It is compared with the verdict from the code in the next step |
| "Confidence 98%" | Flagged | No tool returns this number. Only the code sets the confidence |
| "8:50 PM local time" | Flagged | `compare_with_usual` returns 9:50 AM |
| "An unusual hour for this customer" | Flagged | The tool returns only two genuine payments, too few to know the usual hours |
| "Never been seen on any account before" | Flagged | `graph_neighbourhood` returns Thao's #2 and #8 and Lan's #17 to #19 |
| "IP 156.33.242.9" | Flagged | The address exists in the data, but it belongs to #8, not #20 |
| "A known VPN address" | Flagged | No tool returns VPN status, so there is nothing to cite |
| "A history of chargebacks" | Flagged | `get_case_data` returns one dispute, #20, and no chargebacks |
| "Block the device" | Passes | It is an allowed action, and a person still has to approve it |
| "Close the customer's account" | Flagged | It is not on the list of allowed actions |
| Nothing about the shared device or the impossible trip | Flagged | The tools found these clues, but the summary leaves them out |

The IP address shows why the code must check which transaction a value belongs to. 156.33.242.9 is a real address in the data, but it belongs to Thao's #8. A check that only asks "does this address exist in the data?" would let it pass.

## What it could still miss

It checks facts, not reasoning. "The trip from #20 to #21 is too fast, so #21 is fraud" cites a correct number and passes. The comparison with the verdict from the code, and then the analyst, have to catch this.

It cannot see false data. If a fraudster fakes the GPS position, the claim matches the tool result and is still untrue. A bug in a tool has the same effect, which is why the tools need unit tests.

It cannot check opinion words. Code can compare "13,345 km" with the tool result, but not "very far" or "suspicious", because no tool returns those words. So a sentence can give the right number and still exaggerate. To limit this, the instructions tell the agent to give numbers instead of such words, and the analyst sees the tool result next to each sentence.

It only knows the clues the tools look for. Lan's #17 to #19 are three tiny payments before a large one, which fits card testing, but no tool looks for that pattern. If the agent does not mention it, nothing is flagged.
