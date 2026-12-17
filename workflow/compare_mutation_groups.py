import csv
from pathlib import Path

input_file = Path(
    "amr_analysis/curated_results/resistance_mutation_matrix.csv"
)

output_file = Path(
    "amr_analysis/curated_results/groupwise_mutation_frequency.csv"
)

ruti = ["R2", "R7", "R10", "R11", "R13"]
suti = ["S2", "S3", "S4", "S6", "S12"]

with input_file.open(newline="") as file:
    reader = csv.DictReader(file)
    results = []

    for row in reader:
        mutation = row["Element"]

        if mutation.startswith("nfsA_"):
            category = "POINT_DISRUPT"
        else:
            category = "POINT"

        ruti_count = sum(
            row[sample] == "1" for sample in ruti
        )

        suti_count = sum(
            row[sample] == "1" for sample in suti
        )

        results.append({
            "Mutation": mutation,
            "Category": category,
            "RUTI_count": ruti_count,
            "RUTI_percent": ruti_count / 5 * 100,
            "SUTI_count": suti_count,
            "SUTI_percent": suti_count / 5 * 100
        })

with output_file.open("w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=results[0].keys()
    )
    writer.writeheader()
    writer.writerows(results)

print("Mutation comparison created.")
print("Mutations compared:", len(results))
print("Saved to:", output_file)
