#!/usr/bin/env bash
# Quick alignment summary used in the report.
set -euo pipefail

BAM=${1:?usage: alignment_stats.sh file.bam}

samtools flagstat "$BAM"
samtools idxstats "$BAM" | sort -k3,3nr | head -5

# Mean depth over the amplicon (chr13:32337161-32337345)
samtools depth -a -r chr13:32337161-32337345 "$BAM" \
  | awk '{s+=$3} END {printf "Mean depth: %.0fx\n", s/NR}'
