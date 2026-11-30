"""Compare two VesselAudit outputs: audit_diff.py before.txt after.txt [min_change]"""
import sys
def ld(f):
    d={}
    for l in open(f):
        if l.startswith('METRIC'):
            a=l.strip().split(','); d[tuple(a[1:4])]=(float(a[4]),a[5])
    return d
a,b=ld(sys.argv[1]),ld(sys.argv[2]); th=float(sys.argv[3]) if len(sys.argv)>3 else .5
for k in b:
    if k in a and abs(a[k][0]-b[k][0])>th: print('%-48s %10.2f -> %10.2f %s'%(' '.join(k),a[k][0],b[k][0],a[k][1]))
