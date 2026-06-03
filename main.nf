nextflow.enable.dsl=2

params.vcf    = "/home/ganapathirajan/03_vcf_pipeline/NA12878_chr21_vep.vcf"
params.outdir = "/home/ganapathirajan/03_vcf_pipeline/results"

process FILTER_VARIANTS {
    publishDir params.outdir, mode: 'copy'
    input:
    path vcf
    output:
    path "filtered.vcf"
    script:
    """
    bcftools view -f PASS ${vcf} > filtered.vcf
    """
}

process RANK_VARIANTS {
    publishDir params.outdir, mode: 'copy'
    input:
    path vcf
    output:
    path "ranked_variants.tsv"
    script:
    """
    python3 /home/ganapathirajan/03_vcf_pipeline/scripts/rank_variants.py ${vcf} ranked_variants.tsv
    """
}
workflow {
    vcf_ch   = Channel.fromPath(params.vcf)
    filtered = FILTER_VARIANTS(vcf_ch)
    RANK_VARIANTS(filtered)
}
