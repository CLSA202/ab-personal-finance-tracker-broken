"""
reporter.py
BUG 4: prints a single flat summary — no monthly breakdown, no month headers.
The evaluator looks for patterns like "january|jan|2024-01" in stdout.
None of those will appear here.
"""


def format_amount(amount: float) -> str:
    return f"N{abs(amount):,.2f}"   # also missing the ₦ symbol, minor cosmetic


def print_report(monthly: dict) -> None:
    """
    BUG 4: 'monthly' is actually a flat {category: [tx, ...]} dict here
    because categoriser is broken. Even if it weren't, this function
    prints no month headers — just overall category totals.
    """
    print("\n--- Spending Summary ---")

    total_income = 0.0
    total_spent = 0.0

    for category, txs in monthly.items():
        total = sum(tx["amount"] for tx in txs)
        label = category.title()
        print(f"  {label:<18} {format_amount(total):>12}")

        if category == "income":
            total_income += total
        else:
            total_spent += abs(total)

    print("------------------------")
    print(f"  {'Total income:':<18} {format_amount(total_income):>12}")
    print(f"  {'Total spent:':<18} {format_amount(total_spent):>12}")
    print(f"  {'Net:':<18} {format_amount(total_income - total_spent):>12}")
    print()