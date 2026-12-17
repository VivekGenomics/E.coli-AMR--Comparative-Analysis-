
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
from pathlib import Path

# Input and output files
input_file = Path(
    "amr_analysis/curated_results/acquired_amr_gene_matrix_refined.csv"
)

output_file = Path("figures/acquired_amr_gene_heatmap.png")

# Read the AMR gene matrix
data = pd.read_csv(input_file, index_col=0)

# Convert categorical values into numerical codes for plotting
numeric_data = data.replace({
    "0": 0,
    "1": 1,
    "P": 2
}).astype(int)

# Define heatmap colours
cmap = ListedColormap([
    "#eeeeee",  # Not detected
    "#2878B5",  # Confirmed detection
    "#F4A340"   # Partial detection
])

# Create figure
plt.figure(figsize=(13, 9))

sns.heatmap(
    numeric_data,
    annot=data,
    fmt="",
    cmap=cmap,
    vmin=0,
    vmax=2,
    linewidths=0.5,
    linecolor="white",
    cbar=False
)

# Separate RUTI and SUTI isolates
plt.axvline(x=5, color="black", linewidth=2)

# Add legend
legend_items = [
    Patch(facecolor="#2878B5", label="Confirmed detection"),
    Patch(facecolor="#eeeeee", label="Not detected"),
    Patch(facecolor="#F4A340", label="Partial detection")
]

plt.legend(
    handles=legend_items,
    loc="upper center",
    bbox_to_anchor=(0.5, -0.10),
    ncol=3,
    frameon=False
)

plt.title(
    "Acquired AMR Gene Detection Across E. coli Isolates",
    fontsize=15,
    fontweight="bold",
    pad=18
)

plt.xlabel("E. coli isolates")
plt.ylabel("AMR-associated elements")

plt.tight_layout()

# Save figure
plt.savefig(output_file, dpi=300, bbox_inches="tight")

print("Heatmap generated successfully.")
print("Saved to:", output_file)

plt.show()
