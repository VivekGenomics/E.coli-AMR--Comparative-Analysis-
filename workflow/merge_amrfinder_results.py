import csv
from pathlib import Path

samples = [
    "R2", "R7", "R10", "R11", "R13",
    "S2", "S3", "S4", "S6", "S12"
]

input_dir = Path("amr_analysis/raw_tool_outputs/amrfinderplus")
output_file = Path("amr_analysis/curated_results/amrfinder_all_samples.csv")

all_rows = []

for sample in samples:
    input_file = input_dir / f"{sample}_amrfinder.tsv"

    with input_file.open("r", newline="") as file:
        reader = csv.DictReader(file, delimiter="\t")

        for row in reader:
            row["Sample_ID"] = sample
            row["Clinical_group"] = (
                "RUTI" if sample.startswith("R") else "SUTI"
            )
            all_rows.append(row)

if all_rows:
    fieldnames = ["Sample_ID", "Clinical_group"] + [
        key for key in all_rows[0] if key not in
        ("Sample_ID", "Clinical_group")
    ]

    with output_file.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_rows)

    print(f"Total findings merged: {len(all_rows)}")
    print(f"Saved to: {output_file}")
else:
    print("No findings found.")

