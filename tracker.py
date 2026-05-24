"""
Personal Finance Tracker
BUG 1: uses positional argument instead of --file
BUG 2: exits with sys.exit(0) on error instead of sys.exit(1)
"""

import sys
from categoriser import categorise
from reporter import print_report
from loader import load_transactions


def main():
    # BUG 1: positional arg — evaluator calls python3 tracker.py --file <path>
    # this will blow up because sys.argv[1] would be "--file", not the path
    if len(sys.argv) < 2:
        print("Usage: python3 tracker.py <transactions.csv>")
        sys.exit(0)   # BUG 2: should be sys.exit(1) on bad usage

    filepath = sys.argv[1]   # picks up "--file" as the path, not the actual file

    try:
        transactions = load_transactions(filepath)
    except FileNotFoundError:
        print(f"File not found: {filepath}")
        sys.exit(0)   # BUG 2: should be sys.exit(1)
    except Exception as e:
        print(f"Something went wrong: {e}")
        sys.exit(0)   # BUG 2: should be sys.exit(1)

    categorised = categorise(transactions)
    print_report(categorised)


if __name__ == "__main__":
    main()