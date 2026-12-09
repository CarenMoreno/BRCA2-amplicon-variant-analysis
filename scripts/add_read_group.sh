#!/usr/bin/env bash
# FreeBayes stops with an error if the BAM read group has no sample name (SM).
# BWA-MEM in Galaxy wrote only an ID, so I added the missing fields here.
set -euo pipefail

IN=${1:?usage: add_read_group.sh input.bam}
OUT=SRR19413474.hg38.bwa-mem.bam

samtools addreplacerg \
  -r "ID:grupo1" -r "SM:muestra1" -r "LB:lib1" \
  -r "PL:ILLUMINA" -r "PU:unit1" \
  -o "$OUT" "$IN"
samtools index "$OUT"
