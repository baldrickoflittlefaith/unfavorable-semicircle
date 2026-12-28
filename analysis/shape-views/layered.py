# usage: python layered.py [NAME...] > layered.txt      the marks are in CHECKS.txt
import sys,numpy as np; sys.path.insert(0,"analysis/shape-views")
from shapes import *
from scipy.spatial import cKDTree
i=np.arange(2000)+.5; ph=np.arccos(1-i/2000); th=np.pi*(1+5**.5)*i; D=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1)
c15,s15=np.cos(np.radians(15)),np.sin(np.radians(15)); ax="red green blue".split()
for n in sys.argv[1:] or S:
    U,Q,k=load(n); rng=np.random.default_rng(0); V=Q+rng.uniform(-.5,.5,Q.shape)*(k if n!="hull" else 0); 
    print("\n%s: %d different points, sides %s levels, stretched %.2f times"%(n,len(U),np.ptp(U,axis=0).round().astype(int).tolist(),k))
    if len(U)<2000: print("   CAN'T TELL: under 2,000 different points"); continue
    if len(V)>400000: V=V[rng.choice(len(V),400000,replace=False)]
    T=cKDTree(V); r=np.random.default_rng(1).choice(len(V),min(30000,len(V)),replace=False); ok=[[],[],[]]; few=0
    for R in (7,9,12):
        N=[]; full=0
        for s in range(0,len(r),500):
            for q in T.query_ball_point(V[r[s:s+500]],R):
                if len(q)<25: continue
                full+=1; q=V[q]; q=q-q.mean(0); w,e=np.linalg.eigh(q.T@q/len(q))
                if w[0]<.25*w[1]: N.append(e[:,0])
        N=np.array(N).reshape(-1,3); m=len(N); print("   patch %2d: %d patches with 25 points, clear surface at %.2f of places (%d)"%(R,full,m/len(r),m),end=" ")
        if m<500: few+=1; print("too few"); continue
        A=np.abs(N); f=(A>c15).mean(0); sd=(A<s15).mean(0); t=f+sd; print("| facing, side-on, together:",", ".join("%s %.2f %.2f %.2f"%(c,x,y,z) for c,x,y,z in zip(ax,f,sd,t)))
        for a in range(3): ok[a].append(t[a]>=.5 and t[a]>=max(t[b] for b in range(3) if b!=a)+.2 and f[a]>=.01 and sd[a]>=.4)
        g=np.abs(N[:8000]@D.T); x=(g>c15).mean(0)+(g<s15).mean(0); b=x.argmax(); print("             best of 2,000 directions: %.2f along %s; the middle one %.2f"%(x[b],D[b].round(2).tolist(),np.median(x)))
    y=[ax[a] for a in range(3) if sum(ok[a])>=2]; print("   ANSWER:","CAN'T TELL (too few clear patches)" if few>=2 else "YES along "+y[0] if y else "NO")
