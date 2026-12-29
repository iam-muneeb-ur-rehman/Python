"""Draw a chart and save it as a picture."""

import tempfile
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # works without a screen
import matplotlib.pyplot as plt

months, sales = ["Jan", "Feb", "Mar", "Apr"], [12, 18, 9, 22]

figure, axes = plt.subplots(figsize=(6, 3.5))
axes.bar(months, sales, color="#0f6e6a")
axes.set(title="Sales by month", ylabel="Items")

path = Path(tempfile.gettempdir()) / "sales.png"
figure.savefig(path, dpi=150, bbox_inches="tight")
print("Chart saved to", path)
