"""E: which part of the whole list LOCUS covers.  nice PYTHON -B analysis/remesh-order/cover.py WORK > analysis/remesh-order/cover.txt"""
import sys; sys.path[:0]=["analysis/remesh-order"]
import numpy as np, rule
W=sys.argv[1]; e=np.load(W+"/locus-7-remesh.npz")["e"]; R=rule.remesh(7).reshape(-1); k=np.where(e>=0,R[e.clip(0)],-1); T=R.max()+1; ok=np.nonzero(k>=0)[0]
print("edges in the whole cube",T,"| first placed group",ok[0],"rank",k[ok[0]],"| last placed group",ok[-1],"of",len(e),"rank",k[ok[-1]],"= share %.5f of the list of edges"%(k[ok[-1]]/T)); d=np.unravel_index(e[ok[-5:]],(3,128,128,128)); print("last five edges (axis, x, y, z)",np.stack(d,1).tolist())
C=128*64*64*0; per=3*64**3-3*64**2+0; inside=8*3*64*63*63; print("ranks before the first middle plane",inside,"| groups there",(k[ok]<inside).sum(),"| groups after",(k[ok]>=inside).sum())
each=(T-inside)//3; print("groups on middle planes 1, 2, 3 by their edges",[int(((e[ok]//128**3!=a)&(np.stack(np.unravel_index(e[ok],(3,128,128,128)))[1+a]==64)&(k[ok]>=inside)).sum()) for a in range(3)])
F=np.unravel_index(e[ok],(3,128,128,128)); z=(k[ok]>=inside)&(F[0]!=2)&(F[3]==64); xy=np.stack([F[1][z],F[2][z]],1); print("third plane: quarters in the order listed",[int(v) for i,v in enumerate((xy[:,0]>=64)*2+(xy[:,1]>=64)) if i==0 or True][::max(1,len(xy)//40)])
g=np.array([np.searchsorted(ok,131025-a) for a in (200,0)]); b=np.searchsorted(ok,131025); s=k[ok]; dr=s[1:]-s[:-1]; print("ranks skipped where LOCUS 0 ends and LOCUS 1 begins",s[b]-s[b-1],"| typical over 47 groups",np.median(s[47:]-s[:-47]),"| 90 percent",np.quantile(s[47:]-s[:-47],.9))
w=s[ok<131025]; print("ranks of the last ten before the join",s[b-10:b].tolist(),"first ten after",s[b:b+10].tolist())
