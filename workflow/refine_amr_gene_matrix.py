import csv
from pathlib import Path

input_file = Path(
    "amr_analysis/curated_results/amrfinder_all_samples.csv"
)

output_file = Path(
    "amr_analysis/curated_results/acquired_amr_gene_matrix_refined.csv"
)

samples = [
    "R2", "R7", "R10", "R11", "R13",
    "S2", "S3", "S4", "S6", "S12"
]

# Store detection status for each gene in each sample
detections = {}

with input_file.open(newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["Type"] != "AMR" or row["Subtype"] != "AMR":
            continue

        gene = row["Element symbol"]
        sample = row["Sample_ID"]
        method = row["Method"]

        detections.setdefault(gene, {})

        # Non-partial detection takes precedence over partial
        if method == "PARTIALX":
            if detections[gene].get(sample) != "1":
                detections[gene][sample] = "P"
        else:
            detections[gene][sample] = "1"

with output_file.open("w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Element"] + samples)

    for gene in sorted(detections):
        row = [
            gene,
            *[detections[gene].get(sample, "0") for sample in samples]
        ]
        writer.writerow(row)

print("Refined acquired AMR matrix created.")
print("Total distinct genes:", len(detections))
print("Saved to:", output_file)
