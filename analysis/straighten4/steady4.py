"""steady4.py FOLDER : by row, the share of pairs of the whole-season layout (straighten2) that the five runs lacking another fifth keep within one column. FOLDER: that study's out/ folder with SEASON-WIDTH.npz. No graphics card"""
import sys,numpy as np
from collections import Counter
for S,W in (('17',100),('7b',100),('4',92),('5',100),('16',100)):
    z=np.load(f'{sys.argv[1]}/{S}-{W}.npz'); p=z['pos'].astype(int); F=z['folds'].astype(int); p=p-p[0]; at=np.full(p.max()+1,-1); at[p]=np.arange(len(p)); i=np.flatnonzero(p>=W); a=at[p[i]-W]; i,a=i[a>=0],a[a>=0]
    ag=np.mean([abs(q[i]-q[a]-W)<=1 for q in F],0); r=p//W; R=r.max()+1; e=np.array([ag[r[i]==v].mean() if (r[i]==v).any() else 0 for v in range(R)]); m=np.array([(r[i]==v).sum() for v in range(R)]); s=e>=.5; g=[]; v=0
    while v<R:
        if s[v]:
            u=v
            while v<R and s[v]: v+=1
            g.append((u,v-1))
        else: v+=1
    print(f'season {S}: {R} rows; pairs kept {ag.mean():.2f}; steady rows {s.sum()}; stretches of 4 or more steady rows: '+', '.join(f'{a} to {b} (videos {np.flatnonzero(r==a)[0]} to {np.flatnonzero(r==b)[-1]}, kept {e[a:b+1].mean():.2f})' for a,b in g if b-a>=3))
    n=len(p); h=(n-1800)//2; print(f'   the tested part, videos {h} to {h+1799}: rows {r[h]} to {r[h+1799]}, pairs kept {ag[(i>=h)&(i<h+1800)].mean():.2f}, steady {s[r[h]:r[h+1799]+1].sum()} of {r[h+1799]-r[h]+1}'); print('   by row:',' '.join('%.2f'%q for q in e))
