"""Best, 99th percentile and median score per group. usage: summary.py scores.tsv"""
import sys,re,statistics as s
G={}
for l in open(sys.argv[1]):
    c=l.split('\t')
    if c[0]=='TARGET': print('TARGET',c[1]); continue
    g=c[0].split('/')[-2]; G.setdefault(g,[]).append(float(c[1])); G.setdefault('ALL UNRELATED' if '-ctl' in g or g=='control' else 'ALL CANDIDATES',[]).append(float(c[1]))
for g,v in sorted(G.items()): v.sort(); print(f'{g:16s} n {len(v):5d} best {v[-1]:.3f} p99 {v[int(.99*(len(v)-1))]:.3f} median {s.median(v):.3f}')
