import matplotlib.pyplot as plt

systems = ["No Distill", "LLM Distill", "CARD*"]
colors = ["lightgray", "lightgray", "#1f5faf"]

# CIDEr-D, beam 4; slam = SLAM-AAC (LoRA), encoder-based
results = [
    ("AudioCaps", [43.2, 43.5, 55.4], 66.4, 75),
    ("Clotho", [22.3, 22.5, 27.5], 39.0, 45),
]

plt.rcParams.update({"font.size": 36, "pdf.fonttype": 42})

fig, axes = plt.subplots(1, 2, figsize=(26, 6))
for ax, (name, values, slam, xmax) in zip(axes, results):
    bars = ax.barh(systems, values, color=colors, edgecolor="black")
    ax.bar_label(bars, fmt="%.1f", padding=8)
    ax.axvline(slam, color="gray", linestyle="--", linewidth=2.5)
    ax.text(slam - 0.8, -0.75, f"SLAM-AAC (LoRA) {slam}", ha="right", va="center", fontsize=30, color="gray")
    ax.set_xlim(0, xmax)
    ax.set_ylim(2.6, -1.1)
    ax.set_title(name)
    ax.set_xlabel("CIDEr-D (%)")
axes[1].tick_params(labelleft=False)

fig.tight_layout()
fig.savefig("figures/cider_results.pdf", bbox_inches="tight")
