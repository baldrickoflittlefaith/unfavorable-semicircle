"Added after the line test: the four longest lines without their ends. usage: long_lines.py LINES.npz"
import sys, numpy as np, shapes as S
from lines import fits, trace
z=np.load(sys.argv[1]); t,red,gr,cl=S.targets(S.P["PANEL"],True); dots=np.argwhere(gr&~cl).astype(float); L=sorted((z[k] for k in z.files),key=lambda c:-np.hypot(*np.diff(c,axis=0).T).sum())[:4]; ch=[]
for c in L:
    c=c[(c[:,0]>60)&(c[:,0]<200)]; f=fits(c,dots); ch.append(f); print("line at columns",int(c[:,1].min()),"-",int(c[:,1].max()),{k:round(v,2) for k,v in f.items() if k!="ends"},"best arc over free",round(min(f["straight"],f["circle"],f["parabola"])/f["free"],2))
rng=np.random.default_rng(5); r=[]; zero=np.zeros((288,382),bool)
for k in range(60):      # ours: one arc with the same dots per length and scatter, traced by the same tracer and cut to the same rows
    f=ch[k%4]; u=lambda n: rng.random((n,1)); a,b=np.array([30.,190]),np.array([230.,190+rng.uniform(-50,50)]); e=b-a; s0=rng.uniform(-.25,.25); q=lambda u: a+u*e+4*u*(1-u)*s0*np.array([-e[1],e[0]])
    d=(q(u(int(f["dots"]/140*210)))+rng.normal(0,1.2,(int(f["dots"]/140*210),2))).round().astype(int); m=zero.copy(); m[d[:,0].clip(0,287),d[:,1].clip(0,381)]=True; T=trace(m,zero)
    if not T: continue
    c=max(T,key=len); c=c[(c[:,0]>60)&(c[:,0]<200)]
    if len(c)<40: continue
    g=fits(c,np.argwhere(m).astype(float))
    if g: r.append(min(g["straight"],g["circle"],g["parabola"])/g["free"])
print(len(r),"arcs of ours, traced the same way: ratio median",round(np.median(r),2),"95%",round(np.quantile(r,.95),2),"highest",round(max(r),2))
