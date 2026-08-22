import re

CATEGORY_KEYWORDS = {
    "Billing": ["charge", "charged", "payment", "invoice", "refund", "subscription", "price", "billing", "credit card"],
    "Technical": ["error", "bug", "crash", "not loading", "loading", "broken", "technical", "api", "dashboard", "slow"],
    "Account Access": ["login", "log in", "password", "sign in", "account", "locked", "access", "reset"],
}

def classify_message(text: str):
    t = text.lower()
    scores = {k: sum(1 for word in words if word in t) for k, words in CATEGORY_KEYWORDS.items()}
    category, score = max(scores.items(), key=lambda x: x[1])

    if score == 0:
        return "Out of Scope", 0.40

    # Simple deterministic confidence for an auditable prototype.
    confidence = min(0.96, 0.78 + 0.08 * (score - 1))
    return category, confidence
