"""Useful string methods."""

text = "  Python, Java, C++  "

print(repr(text.strip()))
print(text.strip().split(", "))
print(text.replace("Java", "Rust").strip())
print(text.find("Java"), text.count("a"))
print("file.csv".endswith(".csv"), "42".isdigit())
print("-".join(["2026", "12", "29"]))
print("7".zfill(3), "ok".center(10, "*"))
