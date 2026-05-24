"""
categoriser.py
BUG 3: raises KeyError on unknown merchants instead of falling back to 'other'
BUG 4: groups everything into one flat dict — no monthly breakdown
"""

CATEGORY_KEYWORDS: dict[str, list[str]] = {
    "income": [
        "salary", "wages", "income", "credit", "payment received",
        "transfer in", "refund", "cashback",
    ],
    "food": [
        "shoprite", "spar", "supermarket", "grocery", "groceries",
        "chicken republic", "kfc", "mcdonald", "domino", "pizza",
        "bukka", "restaurant", "cafe", "eatery", "food", "drinks",
    ],
    "transport": [
        "uber", "bolt", "taxify", "ride", "transport", "bus",
        "fuel", "petrol", "travel", "flight", "airline",
    ],
    "entertainment": [
        "dstv", "netflix", "spotify", "showmax", "cinema", "movies",
        "ticket", "event", "subscription", "hbo",
    ],
    "bills": [
        "electricity", "nepa", "water", "rent", "internet",
        "cable", "insurance", "hospital", "pharmacy",
    ],
    "airtime": [
        "mtn", "airtel", "glo", "9mobile", "airtime", "data bundle",
    ],
}

# BUG 3: lookup table built once — no default/fallback key
KEYWORD_TO_CATEGORY = {}
for cat, keywords in CATEGORY_KEYWORDS.items():
    for kw in keywords:
        KEYWORD_TO_CATEGORY[kw] = cat


def get_category(description: str) -> str:
    lower = description.lower()
    for kw, cat in KEYWORD_TO_CATEGORY.items():
        if kw in lower:
            return cat
    # BUG 3: raises KeyError instead of returning "other"
    raise KeyError(f"Unknown merchant: {description}")


def categorise(transactions: list[dict]) -> dict:
    """
    BUG 4: returns a flat {category: [tx, ...]} dict — no monthly grouping.
    The evaluator expects months as separate sections in stdout.
    """
    flat: dict = {}

    for tx in transactions:
        category = get_category(tx["description"])   # will raise on unknown
        tx["category"] = category
        if category not in flat:
            flat[category] = []
        flat[category].append(tx)

    return flat