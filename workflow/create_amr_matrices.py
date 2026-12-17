import csv
from pathlib import Path

input_file = Path(
    "amr_analysis/curated_results/amrfinder_all_samples.csv"
)

output_dir = Path("amr_analysis/curated_results")

samples = [
    "R2", "R7", "R10", "R11", "R13",
    "S2", "S3", "S4", "S6", "S12"
]

gene_matrix = {}
partial_records = []
mutation_matrix = {}
stress_records = []

with input_file.open(newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        sample = row["Sample_ID"]
        element = row["Element symbol"]

        if row["Type"] == "AMR" and row["Subtype"] == "AMR":
            gene_matrix.setdefault(element, set()).add(sample)

            if row["Method"] == "PARTIALX":
                partial_records.append(row)

        elif row["Type"] == "AMR" and row["Subtype"] in (
            "POINT", "POINT_DISRUPT"
        ):
            mutation_matrix.setdefault(element, set()).add(sample)

        elif row["Type"] == "STRESS":
            stress_records.append(row)


def write_matrix(data, filename):
    output_file = output_dir / filename

    with output_file.open("w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Element"] + samples)

        for element in sorted(data):
            writer.writerow(
                [element] +
                [1 if sample in data[element] else 0 for sample in samples]
            )

    print(f"Created: {output_file}")


write_matrix(gene_matrix, "acquired_amr_gene_matrix.csv")
write_matrix(mutation_matrix, "resistance_mutation_matrix.csv")

# Preserve partial detections separately
if partial_records:
    with (output_dir / "partial_amr_detections.csv").open(
        "w", newline=""
    ) as file:
        writer = csv.DictWriter(
            file, fieldnames=partial_records[0].keys()
        )
        writer.writeheader()
        writer.writerows(partial_records)

# Preserve STRESS findings separately
if stress_records:
    with (output_dir / "stress_biocides_summary.csv").open(
        "w", newline=""
    ) as file:
        writer = csv.DictWriter(
            file, fieldnames=stress_records[0].keys()
        )
        writer.writeheader()
        writer.writerows(stress_records)

print("\nDistinct acquired AMR elements:", len(gene_matrix))
print("Distinct mutation elements:", len(mutation_matrix))
print("Partial AMR records:", len(partial_records))
print("STRESS records:", len(stress_records))
