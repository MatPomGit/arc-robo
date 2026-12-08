"""Render the two-panel figure from the exact diagnostics JSON."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
rows = json.loads((root / "results/diagnostics-v1.1.0.json").read_text())["map"]
prices = list(dict.fromkeys(r["price"] for r in rows))
accuracies = list(dict.fromkeys(r["accuracy"] for r in rows))
fig, axes = plt.subplots(1, 2, sharey=True, figsize=(7.1, 2.45), layout="constrained")
for ax, key, title in zip(axes, ("worse_balance", "worse_always"),
                         ("A. Relative to balance only", "B. Relative to always read"), strict=True):
    counts = {(r["accuracy"], r["price"]): r[key] for r in rows}
    data = [[counts[a, p] for p in prices] for a in accuracies]
    m = ax.imshow(data, cmap="Greys", vmin=0, vmax=30, aspect="auto")
    for y, row in enumerate(data):
        for x, val in enumerate(row):
            ax.text(x, y, str(val), ha="center", va="center",
                    color="white" if val >= 17 else "black")
    ax.set_xticks(range(len(prices)), prices)
    ax.set_yticks(range(len(accuracies)), ("50%", "80%", "100%"))
    ax.set_title(title, fontsize=11)
    ax.set_xlabel("Read price (normalized cost units)")
axes[0].set_ylabel("Signal accuracy")
fig.colorbar(m, ax=axes, label="Higher-cost configurations", shrink=0.9)
fig.savefig(root / "figures/fixed-prior-harm.pdf",
            metadata={"CreationDate": None, "ModDate": None})
