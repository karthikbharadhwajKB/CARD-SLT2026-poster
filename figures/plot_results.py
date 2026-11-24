import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.DataFrame({
    "Dataset": ["AudioCaps"] * 4 + ["Clotho"] * 4,
    "System": ["No Distill", "LLM Distill", "CARD*", "SLAM-AAC (LoRA)"] * 2,
    "CIDEr-D (%)": [43.2, 43.5, 55.4, 66.4, 22.3, 22.5, 27.5, 39.0],
})

sns.set_theme(context="poster", style="whitegrid", font_scale=1.3)
palette = ["#d9d9d9", "#a6a6a6", "#1f5faf", "#6e6e6e"]

fig, ax = plt.subplots(figsize=(20.6, 6.0))
sns.barplot(data=df, x="Dataset", y="CIDEr-D (%)", hue="System", palette=palette, saturation=1, ax=ax)
for bars in ax.containers:
    ax.bar_label(bars, fmt="%.1f", padding=4)
ax.text(0, 78, "+11.9", ha="center", color="#1f5faf", fontweight="bold")
ax.text(1, 50, "+5.0", ha="center", color="#1f5faf", fontweight="bold")
ax.set_xlabel("")
ax.set_ylim(0, 90)
ax.legend(title=None, ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.12), frameon=False)

fig.savefig("figures/cider_results.pdf", bbox_inches="tight")
