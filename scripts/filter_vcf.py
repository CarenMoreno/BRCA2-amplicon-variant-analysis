#!/usr/bin/env python3
"""Keep variants with QUAL >= 30, DP >= 10 and a non-reference genotype.

Writes a minimal VCF without the "chr" prefix, ready for Ensembl VEP.
Usage: python filter_vcf.py input.vcf output.vcf
"""
import sys


def main(vcf_in, vcf_out, min_qual=30.0, min_dp=10):
    kept = []
    with open(vcf_in) as fh:
        for line in fh:
            if line.startswith("#") or not line.strip():
                continue
            f = line.rstrip("\n").split("\t")
            sample = f[9].split(":")
            gt, dp = sample[0], int(sample[1])
            if gt == "0/0" or float(f[5]) < min_qual or dp < min_dp:
                continue
            kept.append("\t".join([
                f[0].replace("chr", ""), f[1], ".", f[3], f[4], f[5],
                ".", ".", "GT:DP:AD", ":".join(sample[:3]),
            ]))

    with open(vcf_out, "w") as out:
        out.write("##fileformat=VCFv4.2\n")
        out.write("#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\tFORMAT\tmuestra1\n")
        out.write("\n".join(kept) + "\n")
    print(f"{len(kept)} variants kept")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
