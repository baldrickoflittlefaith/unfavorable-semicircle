"""python3 -I overlap2.py WORK: overlap.py again with the score needed set to the best score of the controls in screen.py (0.30),
drift limited to +-64 samples, and more candidates: all offsets in screen.py scoring 0.5 or more (60 per pair) and the peaks of whole.py.
share = windows at 0.30 or more / windows where either is not silent. one_silent = windows where only one has sound."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import overlap as O
from overlap import *
import re; O.D=64
w=sys.argv[1]; r=np.concatenate([np.load(f'{w}/s{k}.npz')['rows'] for k in 'AB']); cand=defaultdict(list)
for s,c,a,d,t,tc,j,v in r:
    if t>=12 or d!=1 or v<0.5 or c!=tc: continue
    x,y=DISTINCT.index(int(s)),int(t); o=(a-j)*4
    if x>y: x,y,o=y,x,-o
    if x!=y: cand[x,y].append(o)
wh=defaultdict(list)
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'whole.txt')):
    q=l.split()
    if q[2]=='fwd': wh[DISTINCT.index(int(q[0])),DISTINCT.index(int(q[1]))]+=[int(p.split(':')[0]) for p in q[3:]]
for x in range(12):
    for y in range(x+1,12):
        o=np.sort(cand[x,y]); L=list(wh[x,y])
        if len(o): L+=[int(np.median(q)) for q in sorted(np.split(o,np.where(np.diff(o)>40)[0]+1),key=len)[::-1][:60]]
        res=[]
        for q in L:
            if abs(q)>16337920-220500: continue
            p,n=prof(belt(DISTINCT[x],w),belt(DISTINCT[y],w),q); s=p[:,2]; act=~np.isnan(s); g=act&(np.nan_to_num(s)>=.3)
            if act.sum()<10: continue
            res.append((g.sum()/act.sum(),q-int(np.median(p[g,3])) if g.any() else q,n/SR,g.sum(),act.sum(),(s==0).sum()))
        seen=[]
        for z in sorted(res,key=lambda z:-z[0]):
            if any(abs(z[1]-k)<40 for k in seen): continue
            seen.append(z[1])
            if len(seen)<=3: print(f'{DISTINCT[x]}->{DISTINCT[y]} off {z[1]} ({z[1]/SR:.2f}s) overlap {z[2]:.1f}s share {z[0]:.2f} ({z[3]}/{z[4]}) one_silent {z[5]}',flush=True)
