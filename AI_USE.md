# How I used AI tools

Running notes for the paragraph in the write-up.

## Used for
- Claude Code set up the repository and the commit convention, typed the two case tables into CSV files and checked them against the PDF.
- It wrote the SQL query for shared devices. I asked it to explain the line `UPPER("Device ID")`, because I did not know whether lowercase and uppercase MAC addresses are the same device. They are: a MAC address is a hexadecimal number, so `UPPER` stops the same device from being counted twice.
- It wrote the Python code and the tests for Parts 1 and 2.
- It suggested verdicts and evidence for the transactions. I made the final decisions.
- It drafted the texts for Parts 2 and 3 and the write-up. I questioned the drafts, and several parts changed because of that. See `NOTES.md`.

## Where I disagreed
- The assistant shortened the column titles in the CSV files (for example `Time (GMT+7)` became `time_vn`). I disagreed: the interview adds new data and asks me to run my code on it, so the files should keep the case's own column titles. The titles were changed back.
- The assistant proposed judging each transaction by comparing it with the same customer's earlier transactions. I disagreed that this is enough: it only raises suspicion, so I added a step that looks across all customers for the same device or IP before deciding. See `NOTES.md`.
- For the agent in Part 3, the assistant suggested sending a draft back whenever the model disagreed with the verdict from the fixed rules. I disagreed: forcing the model to agree would hide cases that the rules miss. A wrong fact still sends the draft back, but a different verdict now goes to a human with both opinions.
