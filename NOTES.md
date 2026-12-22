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

## 2. How the agent design changed (Part 3)

The assistant wrote the drafts of the design. I reviewed them, said what was wrong and which direction to take. The design changed four times.

### From a straight line to a graph

The first plan was a straight line of steps. Real cases are harder than that: a check can fail, and the agent may need to go back or stop early. I asked for a graph, where the agent keeps a state (everything it knows about the case so far) and can loop back to an earlier step.

The agent now runs its checks in parallel, stores the results in one shared case record, returns to the draft when a claim has no evidence, and stops for a human after two failed tries. A second graph links customers through devices, IP addresses and positions.

### A smaller diagram

I then asked whether the diagram had become too complex, because an analyst has to understand it quickly. Several boxes repeated each other, so it went from 16 shapes to 12 with the same checks.

### A decision that explains itself

The decide step was unclear. The model chose its own confidence, and nobody could see why, so it could repeat the unexplained 98% from the original summary. I wanted a white box, not a black box: the agent has to show how it reached its decision. This is the idea behind explainable AI (XAI).

Code now sets the confidence from fixed rules that anyone can read, and the model explains which clues led to the result.

### A head start for the analyst

The diagram looked as if the human reviewer started from zero. That wastes the work the agent has already done. I said the analyst should start from what the agent found, to save time.

The agent now hands over its evidence and the reason it stopped. The analyst sees the evidence before the agent's opinion, so that the opinion does not influence them too early.
