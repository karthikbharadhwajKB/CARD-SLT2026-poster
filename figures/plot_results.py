import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.DataFrame({
    "Dataset": ["AudioCaps"] * 4 + ["Clotho"] * 4,
    "System": ["No Distill", "LLM Distill", "CARD*", "SLAM-AAC (LoRA)"] * 2,
    "CIDEr-D (%)": [43.2, 43.5, 55.4, 66.4, 22.3, 22.5, 27.5, 39.0],
})

sns.set_theme(context="poster", style="whitegrid", font_scale=1.5)
palette = sns.color_palette("Blues", 3) + ["0.75"]

fig, ax = plt.subplots(figsize=(26, 4.5))
sns.barplot(data=df, x="Dataset", y="CIDEr-D (%)", hue="System", palette=palette, ax=ax)
for bars in ax.containers:
    ax.bar_label(bars, fmt="%.1f")
ax.set_xlabel("")
ax.set_ylim(0, 75)
sns.move_legend(ax, "center left", bbox_to_anchor=(1, 0.5), frameon=False, title=None)

fig.savefig("figures/cider_results.pdf", bbox_inches="tight")
