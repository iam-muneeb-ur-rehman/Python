"""Count the words of a text and show the most common ones."""

text = "the bus sends the frame and the frame has an id"

counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1

for word, count in sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:4]:
    print(word, count)
