import sys
import pandas as pd

def parse_vcf(vcf_file):
    rows = []
    with open(vcf_file) as f:
        for line in f:
            if line.startswith('#'):
                continue
            parts = line.strip().split('\t')
            if len(parts) < 8:
                continue
            info = parts[7]
            csq = [x for x in info.split(';') if x.startswith('CSQ=')]
            csq_val = csq[0].replace('CSQ=','') if csq else ''
            consequences = [c.split('|')[1] for c in csq_val.split(',') if c]
            rows.append({
                'CHROM': parts[0],
                'POS': parts[1],
                'REF': parts[3],
                'ALT': parts[4],
                'CONSEQUENCE': consequences[0] if consequences else '',
                'GENE': csq_val.split('|')[3] if csq_val else ''
            })
    return pd.DataFrame(rows)

severity = {
    'stop_gained':10,'frameshift_variant':9,
    'splice_acceptor_variant':8,'splice_donor_variant':8,
    'missense_variant':7,'inframe_deletion':6,
    'synonymous_variant':2,'intergenic_variant':1
}

df = parse_vcf(sys.argv[1])
df['score'] = df['CONSEQUENCE'].map(severity).fillna(0)
df = df.sort_values('score', ascending=False)
df.to_csv(sys.argv[2], sep='\t', index=False)
print(f"Done. {len(df)} variants ranked.")
