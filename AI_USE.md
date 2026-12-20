# How I used AI tools

Running notes for the paragraph in the write-up.

## Used for
- Claude Code set up the repository and the commit convention, typed the two case tables into CSV files and checked them against the PDF.
## Where I disagreed
- The assistant shortened the column titles in the CSV files (for example `Time (GMT+7)` became `time_vn`). I disagreed: the interview adds new data and asks me to run my code on it, so the files should keep the case's own column titles. The titles were changed back.
- The assistant proposed judging each transaction by comparing it with the same customer's earlier transactions. I disagreed that this is enough: it only raises suspicion, so I added a step that looks across all customers for the same device or IP before deciding. See `NOTES.md`.
