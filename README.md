
# Comparative Genomic Analysis of Antimicrobial Resistance-Associated Genes in *Escherichia coli*

## Project Overview

This project investigates the distribution of antimicrobial resistance (AMR)-associated genes and selected resistance-associated mutations in a selected collection of *Escherichia coli* ST131 subclade C2 clinical isolates.

A comparative in-silico analysis was conducted between isolates associated with recurrent urinary tract infections (RUTI) and sporadic urinary tract infections (SUTI). Ten complete genome assemblies from a published study were selected, comprising five isolates from each clinical group.

Genome assembly quality was assessed using QUAST, and AMR-associated determinants were screened using NCBI AMRFinderPlus. The resulting data were curated into gene detection matrices and compared descriptively between the two groups.

**This is a computational genomic analysis. Gene detection does not independently establish phenotypic antimicrobial resistance.**

## Research Question

Do the detected antimicrobial resistance-associated gene profiles differ between selected recurrent UTI (RUTI) and sporadic UTI (SUTI) clinical isolates of *E. coli* ST131 subclade C2?

## Objectives

- Retrieve and organise publicly available *E. coli* genome assemblies from NCBI.
- Assess genome assembly statistics using QUAST.
- Identify acquired AMR-associated genes and selected resistance-associated mutations using AMRFinderPlus.
- Construct gene-by-isolate presence/absence matrices.
- Compare AMR-associated gene and mutation detection frequencies between RUTI and SUTI groups.
- Generate visualisations and document the analysis in a reproducible workflow.

## Dataset and Source

The genomes were obtained from the NCBI BioProject:

**BioProject:** [PRJNA887339](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA887339)

The dataset originates from a published study of *E. coli* ST131 subclade C2 isolates associated with recurrent and sporadic urinary tract infections.

A balanced subset of ten complete genome assemblies was selected for this project:

| Sample | Clinical group | Assembly accession | BioSample |
|---|---|---|---|
| R2 | RUTI | GCA_030708055.1 | SAMN31158863 |
| R7 | RUTI | GCA_030707975.1 | SAMN31158867 |
| R10 | RUTI | GCA_030707915.1 | SAMN31158870 |
| R11 | RUTI | GCA_030707895.1 | SAMN31158871 |
| R13 | RUTI | GCA_030707855.1 | SAMN31158873 |
| S2 | SUTI | GCA_030708335.1 | SAMN31158875 |
| S3 | SUTI | GCA_030708315.1 | SAMN31158876 |
| S4 | SUTI | GCA_030708295.1 | SAMN31158877 |
| S6 | SUTI | GCA_030708255.1 | SAMN31158879 |
| S12 | SUTI | GCA_030708175.1 | SAMN31158883 |

**Dataset selection:** Five RUTI and five SUTI assemblies were selected from the available complete assemblies in the source collection. This is a small, purposively selected and balanced subset, not a random or population-representative sample.

Raw genome FASTA files are not included in this GitHub repository. Their NCBI assembly accessions are provided above for retrieval.

## Software and Tools

| Tool | Version | Purpose |
|---|---|---|
| Ubuntu on WSL2 | Ubuntu 26.04 LTS | Computing environment |
| NCBI Datasets CLI | 18.42.0 | Genome retrieval |
| QUAST | 5.3.0 | Genome assembly quality assessment |
| NCBI AMRFinderPlus | 4.2.7 | AMR-associated gene and mutation screening |
| AMRFinderPlus database | 2026-10-29.1 | Reference database |
| Python | 3.14.4 | Data processing and visualisation |
| Git | 2.53.0 | Version control and project management |

The same AMRFinderPlus version, database release and screening approach were used across all ten genomes.

## Workflow

### 1. Genome retrieval and organisation
- Genome assemblies were downloaded from NCBI using the Datasets command-line tool.
- FASTA files and metadata were organised by sample identifier.
- Original genome files were retained separately from processed results.

### 2. Genome assembly quality assessment
- QUAST was used to evaluate assembly statistics.
- Metrics included total assembly length, number of contigs, largest contig, N50, L50 and GC content.
- Individual reports and a combined summary table were generated.

### 3. AMR screening
- Each genome was analysed using NCBI AMRFinderPlus.
- Acquired AMR-associated genes, point mutations, disruptive mutations and biocide-associated determinants were retained.
- Raw outputs were preserved for all ten isolates.

### 4. Data curation
- Individual AMRFinderPlus outputs were merged into a combined dataset.
- Acquired AMR-associated genes and resistance-associated mutations were organised into separate matrices.
- Partial detections were retained separately.
- Group-wise detection frequencies were calculated for RUTI and SUTI isolates.

### 5. Visualisation
- A gene presence/absence heatmap was generated.
- A bar chart showing confirmed acquired AMR-associated element counts per isolate was generated.

## Key Results

### AMRFinderPlus screening

A total of 159 AMRFinderPlus records were obtained across the ten genomes:

| Detection category | Records |
|---|---:|
| Acquired AMR-associated determinants | 82 |
| Point mutations | 70 |
| Disruptive mutations | 3 |
| Biocide-associated determinants | 4 |
| **Total** | **159** |

The acquired AMR-associated category contained 18 distinct elements.
Of the 18 distinct acquired AMR-associated elements identified, 16 had confirmed detections. The remaining two elements, blaTEM and catB3, were detected only partially and were therefore excluded from confirmed gene-frequency and per-isolate count analyses.


### Acquired AMR-associated gene profiles

Three acquired AMR-associated elements were detected in all ten isolates:

- `aac(6')-Ib-cr5`
- `blaCTX-M-15`
- `blaOXA-1`

Other notable observations included:

- `tet(A)` was detected in 5/5 RUTI isolates (100%) and 3/5 SUTI isolates (60%).
- `aac(3)-IIe` was detected in 0/5 RUTI isolates and 3/5 SUTI isolates (60%).
- `aadA2` and `dfrA12` were detected only in the selected RUTI isolates.
- `erm(B)` was detected in one selected SUTI isolate.

These differences describe the selected dataset and should not be interpreted as evidence of greater phenotypic resistance in either group.

### Mutation profiles

Seven point mutation types were detected in all ten isolates, including mutations in `gyrA`, `parC`, `parE`, `ptsI` and `uhpT`.

Three disruptive `nfsA` mutation types were detected at lower frequencies.

### Biocide-associated determinant

`qacEdelta1` was detected in two RUTI and two SUTI isolates (40% in each group). It was analysed separately from acquired antibiotic resistance-associated genes.

### Acquired AMR-associated gene counts

The mean confirmed acquired AMR-associated gene count was:

- RUTI: 6.6 per isolate
- SUTI: 6.8 per isolate

Both groups had a median count of seven.

These are descriptive summaries, not evidence of a statistically significant group difference.

## Figures

### Figure 1. Acquired AMR-associated gene presence/absence heatmap

![AMR gene presence absence heatmap](figures/Figure_1_Acquired_AMR_Gene_Presence_Absence_Heatmap.png)

The heatmap represents confirmed detections, non-detections under the analysis settings and partial detections across the ten isolates.

### Figure 2. Confirmed acquired AMR-associated gene count per isolate

![AMR gene count per isolate](figures/Figure_2_Acquired_AMR_Gene_Count_per_Isolate.png)

The bar chart represents the number of confirmed acquired AMR-associated gene elements detected in each isolate. Partial detections were excluded from confirmed counts.

## Repository Structure

```text
Ecoli_AMR_Project/
│
├── README.md
│
├── data/
│   ├── metadata.csv
│   ├── download_list.csv
│   └── raw_genomes/             # Excluded from GitHub
│
├── quality_control/
│   ├── genome_summary.csv
│   ├── combined_quast_report.csv
│   └── quast_results/
│
├── amr_analysis/
│   ├── raw_tool_outputs/
│   │   └── amrfinderplus/
│   └── curated_results/
│       ├── amrfinder_all_samples.csv
│       ├── acquired_amr_gene_matrix_refined.csv
│       ├── resistance_mutation_matrix.csv
│       ├── groupwise_amr_frequency.csv
│       ├── groupwise_mutation_frequency.csv
│       ├── partial_amr_detections.csv
│       └── stress_biocides_summary.csv
│
├── figures/
│   ├── Figure_1_Acquired_AMR_Gene_Presence_Absence_Heatmap.png
│   └── Figure_2_Acquired_AMR_Gene_Count_per_Isolate.png
│
├── workflow/
│   ├── merge_amrfinder_results.py
│   ├── summarize_amrfinder_categories.py
│   ├── create_amr_matrices.py
│   ├── refine_amr_gene_matrix.py
│   ├── compare_amr_groups.py
│   ├── compare_mutation_groups.py
│   ├── create_amr_heatmap.py
│   └── create_amr_count_plot.py
│
└── report/                       # Final report
```

## Interpretation and Limitations

- Only ten selected genome assemblies were analysed, with five isolates per clinical group.
- The subset was purposively selected and is not necessarily representative of the wider ST131 population.
- A gene recorded as 0 means it was not detected under the selected AMRFinderPlus settings; it does not prove biological absence.
- Partial detections were not treated as confirmed full-length gene detections.
- Gene detection does not establish gene expression or phenotypic antimicrobial resistance.
- No matched phenotypic antimicrobial susceptibility testing was performed as part of this computational analysis.
- Assembly fragmentation, sequence quality, database coverage and detection thresholds can influence the results.
- The results are descriptive and do not establish causation or statistically supported differences between RUTI and SUTI groups.
- Biocide-associated determinants were considered separately from antibiotic resistance-associated genes.

## References and Resources

1. NCBI BioProject: [PRJNA887339](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA887339)
2. NCBI Datasets: https://www.ncbi.nlm.nih.gov/datasets/
3. NCBI AMRFinderPlus: https://github.com/ncbi/amr
4. QUAST: https://quast.sourceforge.net/
5. GitHub repository: https://github.com/VivekGenomics/E.coli-AMR--Comparative-Analysis-.git

---

**Project type:** Independent Bioinformatics Project  
**Organism:** *Escherichia coli*  
**Focus:** Comparative genomics and antimicrobial resistance-associated gene screening  
**Analysis:** In silico comparative analysis
