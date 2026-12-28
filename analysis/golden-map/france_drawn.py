"Second mark: maps of the panel's own best Europe placement drawn as dots by this project, each bent anew. usage: france_drawn.py SHAPES.npz WORLDFOLDER FIT.npz"
import sys, numpy as np, torch
A=sys.argv; sys.argv=["x",A[1],A[2],"-","0","0"]; import europe_null as E, shapes as S
from lib import *
fit=dict(zip(*(np.load(A[3])[k].tolist() for k in ("keys","rows"))))["europe|PANEL|0|0|rigid"]; w=World(A[2]+"/earth.npz"); X,Y,ny,nx=cells(1); rng=np.random.default_rng(31); torch.manual_seed(3); P=S.P["PANEL"]; red=(P[...,0]>64)&(P[...,1]<64)&(P[...,2]<64); r=[]
p=torch.tensor(fit[5:9],device=dev,dtype=torch.float32)[None]; wide=float(p[0,2].exp())
for k in range(10):
    b=torch.tensor([[*rng.uniform(-.15,.15,2),*rng.uniform(-.2,.2,6)]],device=dev,dtype=torch.float32); x,y=bend(X[None],Y[None],b); u,v=turn(x*wide,y*wide,p[:,3:4]); L=w.sample(w.blur(12.,wide),*place("equal-area",p[:,:1],p[:,1:2],u,v))[0,0].view(ny,nx).cpu().numpy()
    d=rng.random((ny,nx)); m=np.where(L>.5,d<.1,d<.0013); q=P.copy(); q[red]=0; q[m&(q.max(-1)<=64)]=(128,0,0); t,*_=S.targets(q,True); Z={"PANEL|T":np.array([a for a,_ in t],np.float32),"PANEL|W":np.array([a for _,a in t],np.float32)}
    e,f=E.window(w,Z); g=f[0,0,1]; r.append(e[0]); print("ours",k,"A rigid whole, held out; bent whole, held out:",e[0].round(3).ravel().tolist(),"found",bool(km(g[2][0,0],g[2][0,1],float(p[0,0]),float(p[0,1]))<.15*wide),flush=True)
r=np.array(r); print("lowest of ten: bent whole",r[:,1,0].min().round(3),"bent held out",r[:,1,1].min().round(3))
