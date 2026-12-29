"""Count each character without Counter."""

text = "mississippi"

counts = {}
for ch in text:
    counts[ch] = counts.get(ch, 0) + 1

for ch, count in sorted(counts.items()):
    print(ch, "#" * count, count)
