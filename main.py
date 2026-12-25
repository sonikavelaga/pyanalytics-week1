import csv
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent / "data" / "expenses.csv"


def load_expenses(path: Path | str) -> list[dict]:
    """Load expenses from a CSV file and convert amount values to floats."""
    expenses: list[dict] = []
    with open(path, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)
    return expenses


def total_spent(expenses: list[dict]) -> float:
    """Return the sum of all expense amounts."""
    return sum(expense["amount"] for expense in expenses)


def totals_by_category(expenses: list[dict]) -> dict[str, float]:
    """Group expenses by category and return a mapping of category to total."""
    totals: dict[str, float] = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0.0) + expense["amount"]
    return totals


def biggest_expense(expenses: list[dict]) -> dict | None:
    """Return the expense dictionary with the largest amount, or None if empty."""
    if not expenses:
        return None
    return max(expenses, key=lambda expense: expense["amount"])


def print_all_expenses(expenses: list[dict]) -> None:
    """Print every expense row in aligned columns along with the overall total."""
    if not expenses:
        print("\nNo expenses found.")
        return

    print(f"\n{'Date':<12} {'Category':<14} {'Description':<28} {'Amount':>8}")
    print("-" * 66)
    for expense in expenses:
        print(
            f"{expense['date']:<12} "
            f"{expense['category']:<14} "
            f"{expense['description']:<28} "
            f"{expense['amount']:>8.2f}"
        )
    print("-" * 66)
    print(f"{'Overall Total':<56} {total_spent(expenses):>8.2f}")


def print_category_totals(expenses: list[dict]) -> None:
    """Print spending totals grouped by category and the overall total."""
    totals = totals_by_category(expenses)
    if not totals:
        print("\nNo expenses found.")
        return

    print(f"\n{'Category':<14} {'Total':>8}")
    print("-" * 24)
    for category, amount in sorted(totals.items()):
        print(f"{category:<14} {amount:>8.2f}")
    print("-" * 24)
    print(f"{'Overall Total':<14} {total_spent(expenses):>8.2f}")


def print_biggest_expense(expenses: list[dict]) -> None:
    """Print the single largest expense."""
    top = biggest_expense(expenses)
    if top is None:
        print("\nNo expenses found.")
        return

    print("\nBiggest Expense:")
    print(f"  Date:        {top['date']}")
    print(f"  Category:    {top['category']}")
    print(f"  Description: {top['description']}")
    print(f"  Amount:      {top['amount']:.2f}")


def main() -> None:
    """Run the interactive expense summary CLI."""
    if not DATA_PATH.exists():
        print(f"Error: Expense file not found at {DATA_PATH}")
        return

    expenses = load_expenses(DATA_PATH)
    actions = {
        "1": print_all_expenses,
        "2": print_category_totals,
        "3": print_biggest_expense,
    }

    while True:
        print("\n=== Expense Tracker ===")
        print("1) Show all")
        print("2) Totals by category")
        print("3) Biggest expense")
        print("4) Quit")

        try:
            choice = input("Choose an option (1-4): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if choice == "4":
            print("Goodbye!")
            break

        action = actions.get(choice)
        if action is None:
            print("Invalid choice. Please enter a number from 1 to 4.")
            continue

        action(expenses)


if __name__ == "__main__":
    main()
