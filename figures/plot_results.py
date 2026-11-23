import matplotlib.pyplot as plt
import numpy as np

datasets = ["AudioCaps", "Clotho"]
cider = {
    "No Distill": [43.2, 22.3],
    "LLM Distill": [43.5, 22.5],
    "CARD*": [55.4, 27.5],
    "SLAM-AAC (LoRA)": [66.4, 39.0],
}
colors = ["#d9d9d9", "#a6a6a6", "#1f5faf", "white"]

plt.rcParams.update({"font.size": 34, "pdf.fonttype": 42})

fig, ax = plt.subplots(figsize=(26, 5.5))
x = np.arange(len(datasets))
w = 0.2
for i, (name, values) in enumerate(cider.items()):
    style = "--" if name.startswith("SLAM") else "-"
    bars = ax.bar(x + (i - 1.5) * w, values, w, label=name, color=colors[i],
                  edgecolor="black", linewidth=2, linestyle=style)
    ax.bar_label(bars, fmt="%.1f", padding=6)

ax.set_xticks(x, datasets)
ax.set_ylabel("CIDEr-D (%)")
ax.set_ylim(0, 80)
ax.grid(axis="y", alpha=0.3)
ax.set_axisbelow(True)
ax.legend(ncol=4, loc="lower center", bbox_to_anchor=(0.5, 1.0), frameon=False)

fig.savefig("figures/cider_results.pdf", bbox_inches="tight")
