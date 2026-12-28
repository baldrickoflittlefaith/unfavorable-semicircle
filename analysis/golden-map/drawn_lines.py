"Coasts, borders and rivers of ten places as green dots (ours), to test the line target. usage: drawn_lines.py EARTH.npz OUT.npz TRUTH.json"
import sys, json, math, numpy as np, torch
from lib import *
import shapes as S
wf,out,tf=sys.argv[1:4]; W=World(wf); X,Y,ny,nx=cells(1); rng=np.random.default_rng(8); T=json.load(open("analysis/golden-map/drawn-truth.json")); Z={}; tr={}
for n,v in T.items():
    if v["bend"]: continue
    w=v["wide"]; f=lambda q: torch.tensor([[math.radians(q)]],device=dev); u,z=turn(X[None]*w,Y[None]*w,f(v["turn"])); L=W.sample(W.blur(max(w/nx*1.5,9.),w),*place(v["proj"],f(v["lon"]),f(v["lat"]),u,z))[1,0].view(ny,nx).cpu().numpy()
    m=rng.random((ny,nx))<np.clip(L/np.percentile(L[L>.02],95),0,1)*.25; p=np.zeros((ny,nx,3),int); p[m]=(128,255,128); t,*_=S.targets(p,True); Z[n+"|T"]=np.array([q for q,_ in t],np.float32); Z[n+"|W"]=np.array([q for _,q in t],np.float32); tr[n]=v; print(n,"dots",int(m.sum()),"line share",round(float(t[3][0].mean()),3))
np.savez_compressed(out,**Z); json.dump(tr,open(tf,"w"),indent=0)
