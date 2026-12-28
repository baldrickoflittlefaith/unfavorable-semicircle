"""Looked at after test 2c of CHECKS.txt: where the squares lie that the calculated list lacks.   PY -B fend19d.py DUALFACES_WORK OLDBLENDER_WORK FOLDER_WITH_pieces-off.npy PICTURE.png > fend19d.txt"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fend19b import *
print("LOOK"); a=np.flatnonzero(em>8); b=np.flatnonzero(ex>8); bs=b[b<STOP]; t=cKDTree(x[b]); d,j=t.query(m[a]); rest=a[d>3]
G=np.c_[x[b][:,:2],np.ones(len(b))]; k=np.linalg.lstsq(G,x[b][:,2],rcond=None)[0]
h=m[rest][:,2]-np.c_[m[rest][:,:2],np.ones(len(rest))]@k; print("rest over plane", np.quantile(h,[0,.1,.5,.9,1]).round(1)); print("rest to nearest calculated off-sheet", np.quantile(d[d>3],[0,.1,.5,.9,1]).round(1), "to nearest calculated of any", np.quantile(cKDTree(x).query(m[rest])[0],[0,.1,.5,.9,1]).round(1))
big=rest[(np.abs(m[rest][:,0]-111)<20)&(np.abs(m[rest][:,1]-214)<20)]; print(len(big), m[big].min(0),m[big].max(0), "list places",big.min(),big.max()); q=x[bs][(np.abs(x[bs][:,0]-111)<15)&(np.abs(x[bs][:,1]-214)<15)]; print("calculated there",len(q), q.mean(0) if len(q) else ""); print("sheet there", sheet(m[big]).min(), sheet(m[big]).max())
off=np.load(sys.argv[3]+"/pieces-off.npy"); print("option off, points near the big patch", (cKDTree(m[big]).query(off)[0]<4).sum(), "FEND near", (cKDTree(m[big]).query(m)[0]<4).sum())
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,3,figsize=(16,6)); 
ax[0].imshow(C3[...,2],extent=[0,255,255,0],cmap="gray"); ax[0].scatter(*m[a][:,:2].T,s=1,c="c"); ax[0].scatter(*m[rest][:,:2].T,s=2,c="r"); ax[1].imshow(C3[...,2],extent=[0,255,255,0],cmap="gray"); ax[1].scatter(*x[bs][:,:2].T,s=1,c="c")
s=np.abs(m[:,1]-214)<2; ax[2].plot(m[s][:,0],m[s][:,2],"k.",ms=2); s=np.abs(x[:STOP][:,1]-214)<2; ax[2].plot(x[:STOP][s][:,0],x[:STOP][s][:,2]+0,"r.",ms=1); ax[2].set_title("cut at green 214: FEND black, calculated red"); plt.tight_layout(); plt.savefig(sys.argv[4],dpi=70)
