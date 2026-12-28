"""The passage that returns 556.5 s later: found in the restored sound, and in the sound as posted?  python -B return.py WORK RELOCK.webm"""
import sys
from across import *
from scipy.signal import butter,sosfiltfilt,correlate
W,f=sys.argv[1:3]; R=load(f); y=np.fromfile(W+"/restored.f32","<f4").reshape(-1,2); kept=np.load(W+"/kept.npy"); raw=lambda t:kept[int(t*SR/(P-G))]/61
bp=butter(4,[60,1350],"band",fs=SR,output="sos")
def best(x,t,u,c):
    a=sosfiltfilt(bp,x[int(t*SR):int((t+1)*SR),c].astype(float)); b=sosfiltfilt(bp,x[int((u-4)*SR):int((u+5)*SR),c].astype(float)); o=[]
    for z in (a,a[::-1]):
        v=correlate(b,z,"valid",method="fft"); e=np.cumsum(np.r_[0,b*b]); v/=np.sqrt((e[len(z):]-e[:-len(z)])*(z*z).sum()); o.append(np.abs(v).max())
    return o
for c in (0,1):
    A=[];B=[]
    for t in range(584,596,1): A.append(best(y,t,t+556.49,c)); B.append(best(R,raw(t),raw(t+556.49),c))
    A,B=np.array(A),np.array(B); print("side",c,"12 pieces of 1 s, restored: middle %.2f, best %.2f, backwards %.2f | as posted: middle %.2f, best %.2f, backwards %.2f"%(np.median(A[:,0]),A[:,0].max(),np.median(A[:,1]),np.median(B[:,0]),B[:,0].max(),np.median(B[:,1])))
