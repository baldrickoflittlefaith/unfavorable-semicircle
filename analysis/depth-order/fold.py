"""The first and last 1,024 samples of each clip are the coder's fade: y = w(wx + w'x') at the end, w(wx - w'x') at the start (x' = mirrored).
Find each clip's exact edges from that mirror symmetry, using DEPTH only.
Every clip turned out to be 97 blocks of 1,024 samples, so both edges are fitted together, 3 samples loose. python3 -I fold.py EDGES.npz ENDS.npz OUT.npz"""
import sys,numpy as np
m=np.load(sys.argv[1])["med"];Z=np.load(sys.argv[2]);S,E=Z["S"],Z["E"];n=1024;t=np.arange(n)+.5;up=np.sin(np.pi/2*t/n)
def sym(y,w,sg):
    u=y/w;k=slice(150,n-150);a=u[k];b=u[::-1][k];g=np.minimum(w,w[::-1])[k]**2;return float((g*(a-sg*b)**2).sum()/(2*(g*(a*a+b*b)).sum()+1e-9)*2)
out=[]
for j in range(len(m)):
    ce=[(sym(m[j][e-n:e],up[::-1],1),e) for e in range(E[j]-900,E[j]+900)];cs=[(sym(m[j][s:s+n],up,-1),s) for s in range(S[j]-300,S[j]+800)]
    D0={e:v for v,e in ce};v,s0,e0=min((c+D0[s+97*n+k],s,s+97*n+k) for c,s in cs for k in range(-3,4) if s+97*n+k in D0);e=(D0[e0],e0);s=(dict((b,a) for a,b in cs)[s0],s0);out.append((s[1],e[1],s[0],e[0]))
o=np.array(out);L=o[:,1]-o[:,0]
print("exact length: ",{int(a):int(b) for a,b in zip(*np.unique(L,return_counts=True))});print("mirror misfit, start median %.3f, end median %.3f (0 perfect, 1 none)"%(np.median(o[:,2]),np.median(o[:,3])))
print("not the usual:",[(j+1,int(L[j]),round(o[j,2],2),round(o[j,3],2)) for j in range(len(m)) if abs(L[j]-np.median(L))>2])
np.savez(sys.argv[3],S0=o[:,0].astype(int),E0=o[:,1].astype(int),ms=o[:,2],me=o[:,3])
