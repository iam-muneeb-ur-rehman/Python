"""Measure how alike two words are with difflib."""

from difflib import SequenceMatcher, get_close_matches

print(round(SequenceMatcher(None, "receive", "recieve").ratio(), 2))
print(get_close_matches("pyhton", ["python", "java", "typhoon"]))
