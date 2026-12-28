"""DEPTH: the circle of 100 pieces against the 22 neighbours known from 574016 and BRINE, which were not used.  Use: python3 -B depth_circle.py LABELS.npz OUT.npy > depth_circle.txt"""
import sys; sys.path.insert(0,"analysis/mnat-round3"); from circle import *; import csv
l=np.load(sys.argv[1])["label"]; num=[int(r["depth_number"]) for r in csv.DictReader(open("analysis/depth/clips.tsv"),delimiter="\t") if r["file"]=="long"]; v=np.full(max(num)+1,-1); v[num]=l; Q=100; W=np.exp(2j*np.pi*np.arange(Q)/Q)
s,p=solve(tri(v,55,34),Q,2000); at=np.round(p).astype(int)%Q; print("arrow",round(s,1)); H=len(v)//2; q=[np.round(solve(tri(np.where(m,v,-1),55,34),Q,2000)[1]).astype(int)%Q for m in (np.arange(len(v))<H,np.arange(len(v))>=H)]
d=lambda a,b:max(np.bincount((a-b)%Q).max(),np.bincount((a+b)%Q).max()); print("pieces at the same place, first half against whole",d(q[0],at),", second half",d(q[1],at),"of 100 (after one common turn)")
K=[[36,45,51,52,95,26,71,48,6,1],[18,82,30,97,13,68],[76,54,39,34],[56,64,38,60,50],[11,47]]; print("steps on the circle between known neighbours:",[[int((at[b-1]-at[a-1]+50)%Q-50) for a,b in zip(r,r[1:])] for r in K]); print("places:",[[int(at[a-1]) for a in r] for r in K])
o=np.argsort(at); print("round the circle:",[int(a)+1 for a in o]); np.save(sys.argv[2],np.r_[at,v])
