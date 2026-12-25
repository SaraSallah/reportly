import re

PAIR_PATTERN = re.compile(r"([a-z]{3})-([a-z]{3})", re.IGNORECASE)


def parse_currency_pair(topic):
    """Turn "usd-egp" into ("USD", "EGP"), or raise ValueError."""
    match = PAIR_PATTERN.fullmatch(topic.strip())
    if not match:
        raise ValueError("topic must be a currency pair like usd-egp")

    base, target = match[1].upper(), match[2].upper()
    if base == target:
        raise ValueError("topic must contain two different currencies")
    return base, target
