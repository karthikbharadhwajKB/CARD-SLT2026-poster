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
blues = sns.color_palette("Blues", 3)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(17, 5.8))

sns.lineplot(data=probes, x="stage", y="score", hue="probe", palette=[blues[1], blues[2]],
             marker="o", markersize=16, linewidth=4, ax=ax1)
ax1.axhline(probe["_meta"]["chance_map"], color="gray", linestyle="--", linewidth=3,
            label="Chance mAP (0.125)")
ax1.set_title("(a) Linear probes of teacher stages", fontsize=28, pad=24)
ax1.set_xlabel("")
ax1.set_ylabel("Probe score")
ax1.set_ylim(0, 1.1)
ax1.set_yticks([0, 0.5, 1])
ax1.get_legend().remove()
ax1.text(0, 0.9, "Acoustic detail (R$^2$)", color=blues[1])
ax1.text(3, 0.5, "Sound events (mAP)", color=blues[2], ha="right")
ax1.text(3, 0.02, "Chance mAP (0.125)", color="gray", ha="right")

sns.lineplot(data=align, x="stage", y="CKA", hue="projector", style="projector",
             palette=[blues[2], "gray"], markers=True, markersize=16, linewidth=4, ax=ax2)
ax2.set_title("(b) Projector alignment with teacher stages", fontsize=28, pad=24)
ax2.set_xlabel("")
ax2.set_ylim(0, 1)
ax2.set_yticks([0, 0.5, 1])
ax2.legend(loc="lower left", frameon=False)

fig.tight_layout()
fig.savefig("figures/teacher_stages.pdf", bbox_inches="tight")
