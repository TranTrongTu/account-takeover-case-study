# Working notes

How my approach developed, in order. The final answers go in the write-up.

## 1. How to judge a transaction

**First idea (from the AI assistant):** look at one customer at a time, in time order, and compare each transaction with the one before it. This shows impossible travel, a new device or IP, and patterns such as several tiny payments before a large one.

**My objection:** one customer's history is not enough to call a transaction fraud. It only gives a reason to suspect it. Before deciding, I should look more broadly for evidence.

**The method I settled on:**

| Step | Question | Example |
|---|---|---|
| 1. Suspect | Does this transaction break the customer's own pattern? | New device, impossible travel, odd hour, large amount |
| 2. Broaden | Do the unusual values appear anywhere else? | The same device or IP on another customer's account |
| 3. Explain | Is there an innocent reason? | A company VPN explains an IP abroad. An impossible value is a data error, not fraud |
| 4. Decide | How much evidence is left after step 3? | Several independent clues: fraud. An innocent reason fits: legit. Not enough either way: can't tell |

Steps 1 and 2 are my idea. The assistant added step 3, so that looking more broadly also searches for innocent reasons, not only more suspicion.

