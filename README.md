# VCF Annotation Pipeline — Automated Variant Prioritisation using Nextflow + VEP

![Pipeline](https://img.shields.io/badge/pipeline-Nextflow%20%7C%20bcftools%20%7C%20VEP-blue)
![Dataset](https://img.shields.io/badge/dataset-NA12878%20chr21-green)
![Status](https://img.shields.io/badge/status-complete-brightgreen)
![Platform](https://img.shields.io/badge/platform-Linux%20%2F%20WSL-orange)

## Overview

Automated VCF annotation and variant prioritisation pipeline built with Nextflow DSL2.
Filters PASS variants, parses VEP consequence annotations, and ranks candidates by predicted pathogenicity score.

**Dataset:** NA12878 chr21 — VEP-annotated VCF  
**Scope:** Chromosome 21 variants  
**Output:** 20,001 ranked variants with consequence scores

---

## Biological Question

> *Given a VEP-annotated VCF, which variants are most likely to be functionally significant?*

---

## Pipeline Summary
---

## Key Results

| Consequence | Score | Priority |
|-------------|-------|----------|
| missense_variant | 7.0 | HIGH |
| synonymous_variant | 2.0 | LOW |
| intergenic_variant | 1.0 | NOISE |

**Top candidates:**

| CHROM | POS | REF | ALT | Gene | Consequence | Score |
|-------|-----|-----|-----|------|-------------|-------|
| chr21 | 14582339 | T | C | SAMSN1 | missense_variant | 7.0 |
| chr21 | 14224451 | T | G | RBM11 | missense_variant | 7.0 |
| chr21 | 18297801 | G | A | TMPRSS15 | missense_variant | 7.0 |
| chr21 | 17796901 | G | C | C21orf91 | missense_variant | 7.0 |

---

## Tools & Versions

| Tool | Version | Purpose |
|------|---------|---------|
| Nextflow | DSL2 | Pipeline orchestration |
| bcftools | 1.x | VCF filtering (PASS only) |
| Ensembl VEP | – | Variant consequence annotation |
| Python | 3.x | Variant parsing + scoring |
| pandas | latest | Data manipulation |
| ClinVar | 20260523 | Clinical variant reference |

---

## Repository Structure
---

## How to Reproduce

```bash
# Clone repo
git clone https://github.com/Ganapathirajan/vcf-annotation-pipeline
cd vcf-annotation-pipeline

# Install dependencies
conda install -c bioconda nextflow bcftools
pip install pandas

# Run pipeline
nextflow run main.nf \
    --vcf data/NA12878_chr21_vep.vcf \
    --outdir results/
```

---

## Limitations & Notes

- Analysis restricted to chr21 only
- Scoring = simple consequence-based — not ACMG-validated
- NA12878 = well-characterised reference sample (not disease)
- ClinVar cross-referencing available in data/ folder

---

*Dataset: NA12878 (1000 Genomes, public domain). Not for clinical use.*
