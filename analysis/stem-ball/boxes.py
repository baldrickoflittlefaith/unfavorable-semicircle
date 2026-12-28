"""Test R2: are the 19,824 small faces listed by halved boxes? After layers.py and counts.py.   nice PYTHON -B analysis/stem-ball/boxes.py WORK > analysis/stem-ball/boxes.txt"""
import sys; sys.path[:0]=["analysis/stem-ball","analysis/stem-blender"]; from halves import *
W=sys.argv[1]; R=np.load(W+"/rest.npy")[:,160:].mean((0,2)); ext=np.ptp(np.percentile(R-R.mean(0),[.5,99.5],axis=0),axis=0).max()
s=search(R,3000); print("19,824 small faces",round(float(s[0]),3),flush=True); v=[]
for _ in range(6): p=np.array_split(np.arange(len(R)),16); rng.shuffle(p); v.append(search(R[np.concatenate(p)],1000)[0])
print("shuffled in 16",np.round(v,3),flush=True)
for d in (5,6): Z=np.load(W+f"/ctl{d}.npy"); Z=Z*(ext/np.ptp(Z,0).max()); Z=Z+rng.normal(0,.37,Z.shape); print("control Remesh of the eight units, depth",d,round(float(search(Z@ROT[5],3000)[0]),3),flush=True)
