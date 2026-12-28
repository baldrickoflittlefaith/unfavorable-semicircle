"""The open sides that the 2,667 sent larger faces of POINT leave, and the five faces that close them.   nice PYTHON -B analysis/point-page/walk/open_sides.py > analysis/point-page/walk/open_sides.txt"""
import numpy as np
Z=np.load("analysis/point-page/recovered.npz"); f=Z["f"]
def op(a):
    e=np.sort(np.stack([a,np.roll(a,-1,1)],2).reshape(-1,2),1); u,k=np.unique(e,axis=0,return_counts=True); return {tuple(x) for x in u[k%2==1].tolist()}
o=op(f[:2667]); print("open sides",len(o)); s=[{tuple(sorted((int(q[i]),int(q[(i+1)%4])))) for i in range(4)} for q in f[2667:]]
print("each of the five has 4 open sides:",[len(x&o) for x in s],"; together",len(set.union(*s)&o)); c=[set(q.tolist()) for q in f[2667:]]; print("corners shared by two of the five",[(i+1,j+1,len(c[i]&c[j])) for i in range(5) for j in range(i) if c[i]&c[j]])
