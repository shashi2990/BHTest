"""Assertions for search result counts and display text."""
import re

def parse_count(text):
    value = text.strip()
    if not re.fullmatch(r"(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)", value):
        raise ValueError(f"Unexpected result count: {text!r}")
    return int(value.replace(",", ""))

def normalize_display(text):
    return " ".join(text.split())
