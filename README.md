# FinTrack — Personal Budget & Expense Tracker

CMPSC 131 Final Project

## Description

FinTrack is a command-line Python program that reads transaction records, organizes them by category and month, checks category budgets, finds likely purchase/refund pairs, searches transactions by date, and saves reports and sessions.

The program uses the supplied starter data format and does not import Python's `csv` module.

## Files

- `main.py` — both required classes, analysis methods, and the menu.
- `transactions.txt` — starting sample data.
- `JOURNAL.md` — development journal template. Fill it in with your own dated experiences.
- `demo/` — place your real, captioned screenshots here.

## Requirements

- Python 3
- No third-party packages are required.

## Setup and running

1. Download or clone this repository.
2. Put `main.py` and `transactions.txt` in the same folder.
3. Open a terminal in that folder.
4. Run:

   ```bash
   python main.py
   ```

   On some Windows installations, use `py main.py`.

5. Choose menu option `1` and press Enter to load `transactions.txt`.

## Menu commands

1. **Load transactions from file** — reads comma-separated rows and appends them to the current transaction list.
2. **View all transactions** — prints every loaded transaction.
3. **Add a new transaction** — asks for date, description, category, and amount. Expenses should be negative; income and refunds should be positive.
4. **Category summary** — prints each category's net total and flags a category when its net amount is more negative than its budget limit.
5. **Monthly spending matrix** — prints categories as rows and January through December as columns. Values are net amounts; expenses are negative.
6. **Set a budget limit** — creates or updates a monthly limit for a category.
7. **Find refund/purchase matches** — sorts a copy of the transactions by amount and uses two pointers to find pairs that sum to approximately zero (within one cent). A transaction is used at most once in the returned matches.
8. **Search for a transaction by date** — sorts a copy by calendar date and uses recursive binary search. All transactions on the requested date are returned.
9. **Export report to file** — writes the category summary and monthly matrix to a text report.
10. **Save session** — writes transactions and budgets to `fintrack_save.txt` by default.
11. **Load session** — restores transactions and budgets from a save file.
12. **Quit** — exits the program.

## Transaction data format

Each nonblank line in `transactions.txt` has four comma-separated fields:

```text
MM/DD/YYYY,description,category,amount
```

Example:

```text
01/05/2026,Grocery Mart,Groceries,-86.47
```

The amount is negative for an expense and positive for income or a refund. The file parser uses `strip()` and `split(",")`; it does not use the `csv` module. Descriptions and categories should not contain commas.

## Session save format

The session file has two sections:

```text
TRANSACTIONS
MM/DD/YYYY,description,category,amount
...
BUDGETS
category,monthly_limit
...
```

The `BUDGETS` line marks the start of the budget section.

## Concepts used

- Variables, expressions, and formatted output for financial totals.
- Functions and conditionals for calculations, validation, and menu choices.
- `for` loops and `range()` for the monthly matrix and table output.
- `while` loops for the menu and amount validation.
- String methods (`strip()` and `split()`) for parsing.
- Lists for transactions and sorted copies.
- Two pointers for refund/purchase matching.
- Dictionaries for category totals and budget limits.
- Two-dimensional lists for monthly totals.
- Recursive binary search for date lookup.
- File reading and writing for data, reports, and saved sessions.
- `Transaction` and `BudgetTracker` classes.

## Testing checklist

Run these checks yourself and capture screenshots of the actual terminal output:

- [ ] Load the supplied transaction file.
- [ ] View the transactions.
- [ ] Add a transaction; enter an invalid amount first to test validation.
- [ ] Set a budget and show an over-budget category.
- [ ] Print the monthly matrix.
- [ ] Find the purchase/refund matches in the sample data.
- [ ] Search for a date with multiple transactions, such as `01/22/2026`.
- [ ] Export a report and open the resulting text file.
- [ ] Save a session, then load it in a fresh program run.
- [ ] Quit the program.

## Known limitations

- The simple comma-separated format does not support commas inside descriptions or category names.
- Date input is expected in `MM/DD/YYYY` format.
- The sample program treats category totals as net amounts: expenses are negative and refunds/income are positive. A category's over-budget check uses its net amount.
- The monthly matrix contains net transaction amounts, not a separate expense-only total.
- Refund matching pairs equal-and-opposite amounts within one cent and uses each matched transaction once.
