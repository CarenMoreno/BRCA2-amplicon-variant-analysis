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

