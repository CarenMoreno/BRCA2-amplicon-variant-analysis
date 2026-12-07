# BRCA2-amplicon-variant-analysis
From raw FASTQ to annotated variants: QC, trimming, alignment, variant calling and VEP annotation of a public BRCA2 amplicon dataset (SRR19413474) using Galaxy. Course project, work in progress.

<h1 align="center">BRCA2 amplicon variant analysis</h1>

<p align="center">
  From raw sequencing reads to annotated variants, using Galaxy, FreeBayes and Ensembl VEP
</p>

<p align="center">
  <img src="https://img.shields.io/badge/gene-BRCA2-b3205c?style=for-the-badge" alt="BRCA2">
  <img src="https://img.shields.io/badge/genome-GRCh38%2Fhg38-1f6feb?style=for-the-badge" alt="GRCh38">
  <img src="https://img.shields.io/badge/platform-Galaxy-2c3143?style=for-the-badge" alt="Galaxy">
  <img src="https://img.shields.io/badge/status-work%20in%20progress-e8a317?style=for-the-badge" alt="Work in progress">
  <img src="https://img.shields.io/badge/license-MIT-2ea043?style=for-the-badge" alt="MIT">
</p>

---

## What this is

This repository holds a small variant-analysis project I did for the course *Bases de Datos y Recursos Bioinformáticos* (MSc in Bioinformatics, UNIR). The goal was to follow a clinical genomics workflow from start to finish: look up a hereditary cancer gene in phenotype databases, find public sequencing data, check and clean the reads, align them, call variants and annotate them.

I picked **BRCA2** and the hereditary breast and ovarian cancer syndrome (OMIM 612555, BROVCA2). The data is a public targeted-sequencing run of a BRCA2 amplicon. It is a learning project, so the analysis is deliberately simple. I plan to extend it (see the [roadmap](#roadmap)).

> **A note on the sample.** The library name (`Fig3c_BRCA2_D946V_frameshift_D12_Rep3`) and the mix of alleles at codon 946 suggest this run comes from a genome-editing experiment in cultured cells, not from a patient. I inferred this from the data and could not check the original publication. Nothing here is a clinical interpretation, and none of it is meant for diagnosis.

## Pipeline

```mermaid
flowchart LR
    A["ENA run<br/>SRR19413474"] --> B["FastQC<br/>raw reads"]
    B --> C["Trimmomatic<br/>adapters + quality"]
    C --> D["FastQC<br/>trimmed reads"]
    D --> E["BWA-MEM<br/>hg38"]
    E --> F["FreeBayes<br/>VCF"]
    F --> G["Filter<br/>QUAL ≥ 30, DP ≥ 10"]
    G --> H["Ensembl VEP<br/>GRCh38"]
    H --> I["ClinVar and ACMG<br/>interpretation"]

    classDef data fill:#e8f1ff,stroke:#1f6feb,color:#0b2a5b;
    classDef proc fill:#fff4e0,stroke:#e8a317,color:#5b3a00;
    classDef out fill:#fde8f0,stroke:#b3205c,color:#5b0f2e;
    class A data;
    class B,C,D,E,F,G proc;
    class H,I out;
```

## Results at a glance

| Step | Result |
| --- | --- |
| Input | 34,841 read pairs, Illumina MiSeq, 151 bp |
| Trimming | 32,718 pairs kept (93.9%), 2.8% dropped |
| Alignment | 99.7% of reads aligned, 80.3% as proper pairs |
| Coverage | 98.9% of reads on chr13, one ~185 bp amplicon (chr13:32337161-32337345) at more than 47,000x |
| Variant calling | 39 raw variants, 10 after filtering, 5 of them in BRCA2 |
| Annotation | 10 variants, 7 genes, 6 already in dbSNP |

