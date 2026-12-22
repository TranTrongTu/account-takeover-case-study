# Account takeover case study

Analysis of a fictional card fraud case (3 customers, 21 transactions) for an intern application.

## How to run

You need Python 3 and nothing else: the code uses only the standard library, including SQLite. I tested it with Python 3.13 on Windows. Run every command from the root folder of the repository.

| Command | What it does |
|---|---|
| `python part1/checks.py` | Lists impossible values, such as a latitude below -90 |
| `python part1/travel.py` | Prints distance, hours and speed between each customer's payments, and marks trips above 900 km/h |
| `python part1/shared_devices.py` | Runs the SQL query in `part1/shared_devices.sql` and lists devices used by more than one customer |
| `python part2/new_signal.py` | Flags payments made with a device that another customer used earlier |
| `python part1/test_checks.py` | Runs the tests of the data-quality checks |
| `python part1/test_travel.py` | Tests that an impossible date does not break the travel table |
| `python part2/test_new_signal.py` | Runs the tests of the new signal |

Part 3 is a design, so it has no code to run.

### Add a new transaction

Add one line at the end of `data/transactions.csv`, with the columns in the same order and the amount without commas, then run the commands again. For example:

```
22,Lan,2020-09-21 09:00,50000,Circle K,21.028500,105.854200,14.162.5.77,D8:BB:2C:71:0E:5A
```

## Where to find the answers

Start with [`WRITEUP.md`](WRITEUP.md): it answers all three parts in up to 3 pages, with the verdict table as an appendix. The files below give more detail.

| Part | Files |
|---|---|
| Data | `data/README.md` explains each column |
| 1. Verdicts | `part1/verdicts_lan.md`, `part1/verdicts_thao.md`, `part1/verdicts_minh.md` |
| 2. Rules and new signal | `part2/decision.md`, `part2/signal.md` |
| 3. Agent design | `part3/summary_review.md`, `part3/agent_flow.md`, `part3/tools.md`, `part3/grounding_check.md`, `part3/system_prompt.md`, `part3/evaluation.md` |
| How my thinking changed | `NOTES.md` |
| How I used AI | `AI_USE.md` |

## Commit convention

This repo follows [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <summary>
```

- **type:** `feat` (new behaviour), `fix` (bug fix), `test`, `docs`, `chore` (setup and data files)
- **scope:** `repo`, `data`, `part1`, `part2`, `part3`
- **summary:** imperative ("add", not "added"), lower case, no full stop, 60 characters or fewer
- One logical change per commit. The body explains why when the summary is not enough.
- Commit when a step is done. No backdating and no squashing into one final commit.
