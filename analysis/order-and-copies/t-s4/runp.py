"""runp.py CAP PART OF : the public program on every copy (and the true order, five fifths). Writes p-CAP-PART.tsv and layouts"""
import sys,os,time,numpy as np, new
cap,a,b=map(int,sys.argv[1:]); Z=np.load('copies.npz'); J=[(k,2) for k in Z.files]+[('true',f) for f in (0,1,3,4)]
if cap!=1199: J=[j for j in J if j==('true',2) or j[0].startswith('CN')]
os.makedirs(f'p{cap}',exist_ok=True)
with open(f'p-{cap}-{a}.tsv','w') as F:
    for k,f in J[a::b]:
        t=time.time(); x=Z[k]; hid=np.arange(1800)%5==f; p=new.place_videos(x,92,.3*new.spread(x),1.8,12,cap,hid)
        np.savez_compressed(f'p{cap}/{k}-{f}.npz',x=x,pos=p,hid=hid); F.write(f'{k}\t{f}\t{new.score(x,p,92,hid):.4f}\t{new.shape_score(x,p,92,hid):.4f}\t{p[-1]+1-1800}\t{time.time()-t:.0f}\n'); F.flush()
