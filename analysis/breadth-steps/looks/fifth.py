import sys; sys.stdout=open("/dev/null","w"); exec(open(sys.argv[1]+"/bs/fourth.py").read()); sys.stdout=sys.__stdout__
from scipy.spatial import cKDTree
import collections
def rot(ax,t):
    i,jj=[(1,2),(2,0),(0,1)][ax]; M=np.eye(3); M[i,i]=M[jj,jj]=np.cos(t); M[i,jj]=-np.sin(t); M[jj,i]=np.sin(t); return M
T=np.pi/8; v=z["2.74v"].astype(float); v/=np.linalg.norm(v,axis=1)[:,None]; RY=np.array([rot(1,a*T) for a in range(16)]); RZ=np.array([rot(2,a*T) for a in range(16)])
full=np.einsum("jab,kbc,nc->jkna",RY,RZ,v[ok]).reshape(-1,3)       # 256*177
seen=np.zeros(N,bool); miss=np.zeros(N,bool)
seen[I]=1; seen[I2]=1; seen&=keep
kk,ci,jj=[x.ravel() for x in np.meshgrid(q(16),cs,q(1,16),indexing="ij")]
for cp in (0,1):
    cc=cs if cp==0 else iso
    kk,ci,jj=[x.ravel() for x in np.meshgrid(q(16),cc,q(1,16),indexing="ij")]; L=[(D0+(kk*386+ci)*15+jj-1,(jj,kk,ci),(jj,(kk+1)%16,ci))]
    jj,kk,ci=[x.ravel() for x in np.meshgrid(q(8,15),q(16),cc,indexing="ij")]; L.append((B0+jj*6176+kk*386+ci,(jj,kk,ci),(jj+1,kk,ci)))
    for s,a,b in L:
        A=(a[0]*16+a[1])*n+pos[a[2]]+177*cp; B=(b[0]*16+b[1])*n+pos[b[2]]+177*cp; t=there[s,cp]; g=keep[A]&keep[B]&~t; miss[A[g&seen[B]]]=1; miss[B[g&seen[A]]]=1
miss&=~seen
idx=np.arange(N); cp=(idx%n)//177; cell=idx//n; loc=idx%177; cid=cs[loc]; isoc=np.isin(cid,iso); r=np.where(sz==2,1,1.755)
pos3=np.where((cp==0)[:,None],full[cell*177+loc],-4.8*full[cell*177+loc])*r[:,None]
use=keep&((cp==0)|isoc); U=np.flatnonzero(use); tr=cKDTree(pos3[U]); nb=tr.query_ball_point(pos3[U],1e-4,return_length=True)
for a,b in((0,2),(0,1),(1,2),(1,1)):
    w=(cp[U]==a)&(sz[U]==b)&(cell[U]//16>=1); print("copy",a+1,"shrunk" if b==2 else "large",{int(m_):(int(seen[U][w&(nb==m_)].sum()),int(miss[U][w&(nb==m_)].sum()),round(seen[U][w&(nb==m_)].sum()/max(1,(seen|miss)[U][w&(nb==m_)].sum()),2)) for m_ in np.unique(nb[w])[:9]})
rank=np.empty(len(U),int); G=tr.query_ball_point(pos3[U],1e-4)
first=np.array([min(g_) for g_ in G])==np.arange(len(U)); last=np.array([max(g_) for g_ in G])==np.arange(len(U))
for a,b in((0,2),(0,1),(1,2),(1,1)):
    w=(cp[U]==a)&(sz[U]==b)&(cell[U]//16>=8)&(nb>1); f=lambda m_:(int((seen[U]&m_&w).sum()),int((miss[U]&m_&w).sum())); print(a+1,b,"first in list seen/missing",f(first),"last",f(last),"others",f(~first&~last))
np.savez(BS+"/state.npz",seen=seen,miss=miss,keep=keep,sz=sz,pos3=pos3)
