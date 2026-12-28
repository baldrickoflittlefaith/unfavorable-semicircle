"""Distances between plays that three or more plays share within 2 ms: python passages.py plays.tsv > passages.txt"""
import sys; Z=[l.split("\t") for l in open(sys.argv[1]) if l.split("\t")[0] in ("long","early","late")]; Z=[(z[0],float(z[1]),float(z[2])) for z in Z]
D=sorted((b[1]-a[1],a[0],a[1],b[1]) for a in Z for b in Z if a[0]==b[0] and b[1]>a[1]); G=[[D[0]]]
for d in D[1:]:
    if d[0]-G[-1][-1][0]<.002: G[-1].append(d)
    else: G.append([d])
for g in sorted((g for g in G if len(g)>2),key=len,reverse=True): print("%.3f s apart: %d plays (long %d, early %d, late %d), first copies between %.0f and %.0f s"%(g[0][0],len(g),*[sum(q[1]==k for q in g) for k in ("long","early","late")],min(q[2] for q in g),max(q[2] for q in g)))
print("%d distances in all, over %.0f s"%(len(D),D[-1][0]))
