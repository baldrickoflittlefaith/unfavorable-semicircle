"""Stabilitory Newing's hidden pictures in 3D.  python -B analysis/sn-bars/in_3d.py   (project folder; numpy, matplotlib)
Column 1: only pixels whose three colours are certain. Column 2: with our estimates."""
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image
D="analysis/sn-bars/pictures/"; rd=lambda f: np.asarray(Image.open(D+f).convert("RGB")); r=np.random.default_rng(0)
fig=plt.figure(figsize=(12,17),facecolor="#111")
for i,(n,u) in enumerate((("rate",(255,0,255)),("belt",(255,0,255)),("brother",(0,0,0)))):
    F=rd(n+"-colour-filled.png"); E=rd(n+"-colour-exact-only.png").reshape(-1,3); k=(E!=u).any(1); s=len(F)
    for j,(P,t) in enumerate(((E[k],f"certain colours only: {k.sum():,} of {len(k):,} pixels"),(F.reshape(-1,3),"with our estimates"))):
        a=fig.add_subplot(3,2,2*i+j+1,projection="3d",facecolor="#111"); P=P.astype(float); c=np.clip(P/255*.8+.2,0,1); q=P+r.uniform(-3,3,P.shape); z=r.permutation(len(q))[:40000]
        a.scatter(q[z,0],q[z,2],q[z,1],s=3,c=c[z],linewidths=0); a.set(xlim=(0,255),ylim=(0,255),zlim=(0,255)); a.set_xlabel("red",color="w"); a.set_ylabel("blue",color="w"); a.set_zlabel("green",color="w"); a.view_init(18,-55); a.tick_params(colors="#888",labelsize=6); a.set_title(f"⊕{n.upper()}, {t}",color="w",fontsize=11)
fig.tight_layout(); fig.savefig(D+"in-3d.png",dpi=95,facecolor="#111")
for n in ("rate","belt","brother"):
    P=rd(n+"-colour-filled.png").reshape(-1,3).astype(int); print(n,"with estimates: share within 15 levels of grey %.2f"%(np.ptp(P,axis=1)<=15).mean())
