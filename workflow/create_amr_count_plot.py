
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Read the refined AMR gene matrix
input_file = Path(
    "amr_analysis/curated_results/acquired_amr_gene_matrix_refined.csv"
)

data = pd.read_csv(input_file, index_col=0)

# Count only confirmed detections (1); exclude 0 and P
confirmed_data = data.astype(str).apply(lambda col: col.str.strip() == "1")
gene_counts = confirmed_data.sum(axis=0)

# Identify clinical groups
ruti_samples = ["R2", "R7", "R10", "R11", "R13"]
suti_samples = ["S2", "S3", "S4", "S6", "S12"]

bar_colors = [
    "#2878B5" if sample in ruti_samples else "#E69F00"
    for sample in gene_counts.index
]

# Create bar chart
plt.figure(figsize=(10, 6))

bars = plt.bar(
    gene_counts.index,
    gene_counts.values,
    color=bar_colors,
    edgecolor="black",
    linewidth=0.6
)

# Add count labels above bars
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 0.15,
        str(int(height)),
        ha="center",
        fontsize=10
    )

plt.title(
    "Confirmed Acquired AMR Gene Count per Isolate",
    fontsize=14,
    fontweight="bold"
)

plt.xlabel("E. coli isolates")
plt.ylabel("Number of confirmed acquired AMR genes")

plt.legend(
    handles=[
        plt.Rectangle((0, 0), 1, 1, color="#2878B5", label="RUTI"),
        plt.Rectangle((0, 0), 1, 1, color="#E69F00", label="SUTI")
    ],
    frameon=False
)

plt.ylim(0, gene_counts.max() + 2)
plt.tight_layout()

# Save figure and count table
plt.savefig(
    "figures/acquired_amr_gene_count.png",
    dpi=300,
    bbox_inches="tight"
)

gene_counts.to_csv(
    "amr_analysis/curated_results/acquired_amr_gene_counts.csv",
    header=["Confirmed_AMR_gene_count"]
)

print("Bar chart generated successfully!")
print(gene_counts)

plt.show()
