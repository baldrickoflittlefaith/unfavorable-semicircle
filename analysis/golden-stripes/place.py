"Where in DUAL does each stripe place come from?   python -B analysis/golden-stripes/place.py PICS.npz"
from common import *
g=D[...,1].ravel(); L=(lab>0)*1.; ok=lab>=0; keep=~np.isin(Y,(293,307,361))&(Y<364); A=keep&blk; B=keep&~blk
def src(dy,k,mir): return ((Y+dy)[:,None]*769+((k-XS) if mir else (XS+k))[None,:])
def inrow(v,use):
    a=[];b=[]
    for i in np.flatnonzero(use):
        m=ok[i]; s=L[i][m]; t=v[i][m]; a.append(s-s.mean()); b.append(t-t.mean())
    a=np.concatenate(a); b=np.concatenate(b); return (a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()+1e-9)
R=[]
for mir in (0,1):
    for dy in range(-3,4):
        for k in (range(0,1540) if mir else range(-387,769)):
            s=src(dy,k,mir); v=(g[s]>158)*1.; R.append((inrow(v,A),inrow(v,B),mir,dy,k))
R=np.array(R); print("places tried:",len(R)); 
for n,m in (("mirrored",R[:,2]==1),("not mirrored",R[:,2]==0)):
    q=R[m]; q=q[np.argsort(-q[:,0])][:8]; print(n,"best by blocks A: likeness inside rows A, B, down, c or slide"); print(np.round(q,3))
b=R[R[:,0].argmax()]; _,_,mir,dy,k=b; near=R[(R[:,2]==mir)&(R[:,3]==dy)&(abs(R[:,4]-k)<=6)]; print("around the best:",[(int(r[4]),round(r[0],3),round(r[1],3)) for r in near])
same=(R[:,2]==mir)&(abs((R[:,3]-dy)*769+(R[:,4]-k)*1)<=60)   # one row down is the same as 769 along
far=R[~same]
dy=int(dy);k=int(k); z=[]
for d in range(-170,768-376+1):
    if abs(d)>=10: z.append(inrow((g[src(dy+d,k,mir)]>158)*1.,keep))
print("all rows, in place %.3f; %d slides up or down: best %.3f"%(inrow((g[src(dy,k,mir)]>158)*1.,keep),len(z),max(z)))
for y in (293,307,361): i=(y-173)//2; v=g[src(dy,k,mir)][i]>158; m=ok[i]; print("row",y,"called right: mirrored %.3f, plain %.3f"%((v[m]==(L[i][m]>0)).mean(),((D[y,XS,1]>158)[m]==(L[i][m]>0)).mean()))
