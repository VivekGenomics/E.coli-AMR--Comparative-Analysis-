import csv
from collections import Counter, defaultdict

file_path = "amr_analysis/curated_results/amrfinder_all_samples.csv"

counts = Counter()
elements = defaultdict(set)

with open(file_path, newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        category = (row["Type"], row["Subtype"])
        counts[category] += 1
        elements[category].add(row["Element symbol"])

print("FINDINGS BY TYPE AND SUBTYPE")

for category, count in sorted(counts.items()):
    print(f"\n{category[0]} | {category[1]}: {count} records")
    print("Elements:", ", ".join(sorted(elements[category])))
