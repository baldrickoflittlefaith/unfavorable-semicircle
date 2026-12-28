"""B: top and bottom of the busy band, picture by picture. python3 -B band.py FORM2.npy"""
from common import *
Q=np.asarray(x[EB-46*131072:EB],float).reshape(46,128,1024); e=np.median(Q[20,108:126].reshape(-1,8),0); t=np.tile(e,128); o=[]
for q in Q: b=np.array([abs(r(v,t)) if v.std()>.05 else 1 for v in q])<.6; j=np.flatnonzero(np.convolve(b,np.ones(3),"same")>=2); o.append((int(j.min()),int(j.max())))
print("rows of 4 points, of 128 (top, bottom), pictures 1 to 46:",o); H=[b-a+1 for a,b in o]; print("height in points:",[4*v for v in H])
