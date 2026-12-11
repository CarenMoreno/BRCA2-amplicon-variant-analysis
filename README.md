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

## BRCA2 variants

Annotations use the MANE Select transcript (NM_000059.4).

| Variant | Consequence | Reads | ClinVar |
| --- | --- | --- | --- |
| c.2837A>T, p.Asp946Val (rs55972907) | Missense, exon 11 | 25,089 | Uncertain significance / conflicting |
| c.2990T>A, p.Leu997Ter (rs397507649) | Stop gained, exon 11 | 35 | Pathogenic |
| c.7209C>A and c.7210_7212delinsT (chr13:32355055) | Synonymous and frameshift, exon 14 | 29 | Not classified, weak support |
| c.9003A>C (chr13:32379779) | Synonymous in MANE, splice acceptor in another transcript | 28 | Not classified |

The most interesting one is **p.Asp946Val**, the variant the library is named after. It is a variant of uncertain significance in ClinVar, and VEP returned no SIFT or PolyPhen prediction for it, which fits the kind of variant that gets studied with functional editing assays.

The stop-gained variant **p.Leu997Ter** is pathogenic in ClinVar, but I would not trust the call here. It sits at the very last base of the amplicon, where depth drops from thousands of reads to a few dozen, and FreeBayes called it homozygous from only 35 reads. It would need confirmation with another method.

At codon 946 the reads are a mix of reference (about 30%), D946V (about 33%) and other alleles, including a synonymous change and small deletions. FreeBayes assumes a diploid germline sample, so its genotypes should not be read literally for this dataset.

## Screenshots

<details open>
<summary>Phenotype databases</summary>
<br>
<table>
  <tr>
    <td><img src="docs/images/01_omim_search.png" alt="OMIM search"></td>
    <td><img src="docs/images/02_clinvar_classification.png" alt="ClinVar classification"></td>
  </tr>
  <tr>
    <td align="center"><sub>OMIM: BRCA2 (600185) and BROVCA2 (612555)</sub></td>
    <td align="center"><sub>ClinVar: classifications for BRCA2</sub></td>
  </tr>
</table>
</details>

<details open>
<summary>Quality control before and after trimming</summary>
<br>
<table>
  <tr>
    <td><img src="docs/images/05_fastqc_R2_raw_quality.png" alt="R2 quality before trimming"></td>
    <td><img src="docs/images/07_fastqc_R2_trimmed_quality.png" alt="R2 quality after trimming"></td>
  </tr>
  <tr>
    <td align="center"><sub>R2 per-base quality, raw</sub></td>
    <td align="center"><sub>R2 per-base quality, trimmed</sub></td>
  </tr>
  <tr>
    <td><img src="docs/images/04_fastqc_R1_raw_quality.png" alt="R1 quality before trimming"></td>
    <td><img src="docs/images/08_fastqc_R1_trimmed_adapters.png" alt="R1 adapter content after trimming"></td>
  </tr>
  <tr>
    <td align="center"><sub>R1 per-base quality, raw</sub></td>
    <td align="center"><sub>R1 adapter content after trimming (none left)</sub></td>
  </tr>
</table>
</details>

<details open>
<summary>Variant annotation with Ensembl VEP</summary>
<br>
<table>
  <tr>
    <td><img src="docs/images/10_vep_summary (1).png" alt="VEP summary"></td>
    <td><img src="docs/images/11_vep_results_table.png" alt="VEP results table"></td>
  </tr>
  <tr>
    <td align="center"><sub>VEP summary statistics and consequence types</sub></td>
    <td align="center"><sub>VEP results for the BRCA2 variants</sub></td>
  </tr>
</table>
</details>

The remaining screenshots are in [`docs/images`](docs/images).

## Tools and parameters

| Step | Tool (version) | Parameters |
| --- | --- | --- |
| Quality control | FastQC 0.12.1 | Defaults |
| Trimming | Trimmomatic 0.42 (paired-end) | `ILLUMINACLIP:TruSeq3-SE.fa:2:30:10:8:false`, `SLIDINGWINDOW:4:20`, `MINLEN:50` |
| Alignment | BWA-MEM 0.7.19 | Reference hg38 (canonical chromosomes only) |
| Variant calling | FreeBayes 1.3.10 | Simple diploid calling, no region limit |
| Filtering | `scripts/filter_vcf.py` | QUAL ≥ 30, DP ≥ 10, genotype not 0/0 |
| Annotation | Ensembl VEP, release 116 | GRCh38.p14, Ensembl/GENCODE transcripts, gnomAD, SIFT, PolyPhen, MANE |

Everything up to the VCF ran on a public Galaxy server. I used the same genome build (hg38) in every step. The Ensembl VEP link given in the course points to GRCh37, so I used the GRCh38 one to keep coordinates consistent.

## Reproduce it

1. Download the two FASTQ files (see [`data/README.md`](data/README.md)) and upload them to Galaxy as `fastqsanger.gz`.
2. Run FastQC, Trimmomatic, FastQC again and BWA-MEM with the parameters above.
3. Download the BAM and add a sample name to the read group. FreeBayes fails without it:
   ```bash
   bash scripts/add_read_group.sh bwa_output.bam
   ```
4. Upload the corrected BAM to Galaxy and run FreeBayes.
5. Filter the VCF and check the alignment numbers:
   ```bash
   python scripts/filter_vcf.py SRR19413474.freebayes.vcf SRR19413474.freebayes.filtered.vcf
   bash scripts/alignment_stats.sh SRR19413474.hg38.bwa-mem.bam
   ```
6. Upload the filtered VCF to [Ensembl VEP](https://www.ensembl.org/Homo_sapiens/Tools/VEP) (GRCh38) and download the results as TXT.

## Repository layout

```
brca2-amplicon-variant-analysis/
├── README.md
├── LICENSE
├── .gitignore
├── report/
│   └── Actividad2_Analisis_clinico_genomico_BRCA2.pdf
├── data/
│   └── README.md
├── results/
│   ├── qc/
│   │   ├── fastqc_R1_raw.html
│   │   ├── fastqc_R2_raw.html
│   │   ├── fastqc_R1_trimmed.html
│   │   ├── fastqc_R2_trimmed.html
│   │   └── trimmomatic_log.txt
│   ├── alignment/
│   │   ├── SRR19413474.hg38.bwa-mem.bam
│   │   └── SRR19413474.hg38.bwa-mem.bam.bai
│   ├── variants/
│   │   ├── SRR19413474.freebayes.vcf
│   │   └── SRR19413474.freebayes.filtered.vcf
│   └── annotation/
│       └── SRR19413474.vep.txt
├── scripts/
│   ├── add_read_group.sh
│   ├── alignment_stats.sh
│   └── filter_vcf.py
└── docs/
    └── images/   (11 capturas, ver tabla abajo)

.
├── report/        Final course report (PDF, in Spanish)
├── data/          How to get the public FASTQ files
├── results/
│   ├── qc/        FastQC reports and Trimmomatic log
│   ├── alignment/ BAM and index
│   ├── variants/  FreeBayes VCF and filtered VCF
│   └── annotation/ VEP output
├── scripts/       Small helper scripts
└── docs/images/   Screenshots used in this README
```

## Limitations

- The data covers a single amplicon of about 185 bp, a small part of BRCA2.
- FreeBayes models a diploid germline sample, which does not fit a mix of edited alleles.
- Variant calls were not validated with a second caller or in a genome browser.
- The interpretation relies on ClinVar and on ACMG criteria applied by hand, not on a full classification.

## Roadmap

I want to come back to this when I have more time. Planned next steps:

- [ ] Use a broader public dataset, such as a multi-gene hereditary cancer panel (BRCA1, BRCA2, TP53, PALB2)
- [ ] Add a second variant caller (bcftools or GATK) and compare the calls
- [ ] Inspect the key variants in IGV and add screenshots
- [ ] Quantify editing outcomes with a dedicated tool such as CRISPResso2
- [ ] Apply ACMG/AMP criteria step by step, with the evidence for each one
- [ ] Turn the Galaxy workflow into a reproducible Snakemake or Nextflow pipeline
- [ ] Write an English version of the report

## References

- Landrum MJ, et al. ClinVar: improvements to accessing data. *Nucleic Acids Res.* 2020;48(D1):D835-D844.
- Amberger JS, et al. OMIM.org: Online Mendelian Inheritance in Man. *Nucleic Acids Res.* 2019;47(D1):D1038-D1043.
- Bolger AM, Lohse M, Usadel B. Trimmomatic: a flexible trimmer for Illumina sequence data. *Bioinformatics.* 2014;30(15):2114-2120.
- Li H. Aligning sequence reads, clone sequences and assembly contigs with BWA-MEM. *arXiv:1303.3997.* 2013.
- Garrison E, Marth G. Haplotype-based variant detection from short-read sequencing. *arXiv:1207.3907.* 2012.
- McLaren W, et al. The Ensembl Variant Effect Predictor. *Genome Biol.* 2016;17:122.
- The Galaxy Community. The Galaxy platform for accessible, reproducible and collaborative biomedical analyses: 2022 update. *Nucleic Acids Res.* 2022;50(W1):W345-W351.

## About

I'm Caren Moreno, a biotechnologist (UNSE, Argentina) doing an MSc in Bioinformatics at UNIR. I'm interested in clinical genomics and oncology data. Feel free to open an issue or reach me on [*LinkedIn*](https://www.linkedin.com/in/carenmoreno-biotech/).

## License

Code and scripts are released under the MIT License. The sequencing data belongs to its original authors and is available from ENA under accession SRR19413474.
