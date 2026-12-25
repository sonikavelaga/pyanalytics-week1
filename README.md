# Expense CSV Summariser (Week 1)

A lightweight Python CLI application that reads expense records from `data/expenses.csv` and prints formatted terminal summaries.

## Project Structure

- `main.py` — Loads the CSV data, computes summaries, and runs the interactive menu.
- `data/expenses.csv` — Sample dataset with `date`, `category`, `description`, and `amount` columns.

## How to Run

Make sure you have Python 3 installed, then run:

```bash
python main.py
```

### Menu Options

1. **Show all** — Displays every expense in aligned columns along with the overall total.
2. **Totals by category** — Groups spending by category and verifies the overall total.
3. **Biggest expense** — Shows the single largest expense entry.
4. **Quit** — Exits the program cleanly.
