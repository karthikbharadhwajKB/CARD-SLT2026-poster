import json

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# from the AoRA repo: clap_stage_probe_pca192.json and diagrams/cka_projector.json
probe = json.load(open("../AoRA/clap_stage_probe_pca192.json"))
cka = json.load(open("../AoRA/diagrams/cka_projector.json"))["results"]

stages = ["$t_0$", "$t_1$", "$t_2$", "$t_3$"]
probes = pd.DataFrame({
    "stage": stages * 2,
    "score": [probe[f"CLAP t{i}"]["perceptual_r2"] for i in range(4)]
           + [probe[f"CLAP t{i}"]["semantic_map"] for i in range(4)],
    "probe": ["Acoustic detail (R$^2$)"] * 4 + ["Sound events (mAP)"] * 4,
})
align = pd.DataFrame({
    "stage": stages * 2,
    "CKA": [cka["distilled"][f"stage_{i}"] for i in range(4)]
         + [cka["random-init (n=3)"][f"stage_{i}"] for i in range(4)],
    "projector": ["CARD*"] * 4 + ["Randomly initialized projector"] * 4,
})

sns.set_theme(context="poster", style="whitegrid", font_scale=1.3)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 6.8))

sns.lineplot(data=probes, x="stage", y="score", hue="probe", palette=["#6e6e6e", "#1f5faf"],
             marker="o", ax=ax1)
ax1.axhline(probe["_meta"]["chance_map"], color="#a6a6a6", linestyle="--", label="Chance mAP (0.125)")
ax1.set_title("(a) Linear probes of teacher stages")
ax1.set_ylabel("Probe score")

sns.lineplot(data=align, x="stage", y="CKA", hue="projector", style="projector",
             palette=["#1f5faf", "#6e6e6e"], markers=True, ax=ax2)
ax2.set_title("(b) Projector alignment with teacher stages")

for ax in (ax1, ax2):
    ax.axvspan(-0.5, 1.5, color="#1f5faf", alpha=0.08)
    ax.text(0.5, 1.8, "perceptual stages", ha="center")
    ax.text(2.5, 1.8, "semantic stages", ha="center")
    ax.set_xlim(-0.5, 3.5)
    ax.set_xlabel("")
    ax.set_ylim(0, 2.0)
    ax.legend(title=None, loc="upper left", bbox_to_anchor=(0, 0.91), fontsize=24)
    ax.set_yticks([0, 0.5, 1])

fig.tight_layout()
fig.savefig("figures/teacher_stages.pdf", bbox_inches="tight")
