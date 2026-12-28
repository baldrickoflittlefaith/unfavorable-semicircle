"""python3 -B pairs2.py AVG.npz ROWS.npz [strong] : pairs of videos that share exactly two places, by how far apart the two places are, against 5 shuffles. Added after links.py"""
import sys,numpy as np; from scipy import sparse; from dots import *
g=np.random.default_rng(6); Y=load(sys.argv[1])[0]; num=np.load(sys.argv[2])['num']; v,q,d,b=find(Y); y=d+b[v]
if len(sys.argv)>3: k=(b[v]<=90)&(y>=110); v,q=v[k],q[k]
N=len(Y)
def fair(x):
    x=x[g.permutation(len(x))]
    while True:
        o=np.lexsort((x,v)); dup=o[1:][(v[o][1:]==v[o][:-1])&(x[o][1:]==x[o][:-1])]
        if not len(dup): return x
        for a,e in zip(dup,g.integers(0,len(x),len(dup))): x[a],x[e]=x[e],x[a]
def count(q):
    """over all videos, each pair of places used together; pairs used together m times make m(m-1)/2 pairs of videos"""
    o=np.lexsort((q,v)); vv,qq=v[o],q[o]; c=[]
    for t in range(1,14):
        k=vv[t:]==vv[:-t]; c.append(qq[:-t][k].astype(np.int64)*2500+qq[t:][k])
    u,m=np.unique(np.concatenate(c),return_counts=True); a,e=u//2500,u%2500; s=np.maximum(abs(a//50-e//50),abs(a%50-e%50)); w=m*(m-1)//2; edge=np.isin(a//50,(0,49))|np.isin(a%50,(0,49))
    return np.array([w[(s>=lo)&(s<=hi)].sum() for lo,hi in ((1,2),(3,4),(5,8),(9,16),(17,50))]+[m[s==i].sum() for i in (1,2,3,4,5,6,8,10)]),(u,m,s)
X,(u,m,s)=count(q); L=np.array([count(fair(q))[0] for _ in range(5)])
print(sys.argv[1].split('/')[-1],sys.argv[3:],'dots',len(q)); names=['shared by two videos, places 1-2 apart','3-4 apart','5-8 apart','9-16 apart','17-50 apart']+[f'dot pairs {i} apart in one video' for i in (1,2,3,4,5,6,8,10)]
for i,t in enumerate(names): print('  %-42s %7d  shuffled %9.1f +- %.0f  ratio %.3f'%(t,X[i],L[:,i].mean(),L[:,i].std(),X[i]/L[:,i].mean()))
o=np.argsort(-m)[:6]; print('  commonest pairs:',[(int(a//2500//50),int(a//2500%50),int(a%2500//50),int(a%2500%50),int(c)) for a,c in zip(u[o],m[o])])
