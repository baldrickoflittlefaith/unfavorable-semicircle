"""Controls sent through video as LOCUS was: eight mirrored copies, VP8 at 40 kbit a second, read back and averaged.  nice PYTHON -B analysis/remesh-order/video.py WORK SHAPE [loose]     (runs ffmpeg)"""
import sys, os; sys.path[:0]=["analysis/slim-order","analysis/remesh-order"]
import numpy as np
from locus import groups, raw, turn, encode
import locus
def cuts(n): return np.concatenate([np.arange(t,t+1500) for t in np.linspace(0,n-1500,10).astype(int)])
if __name__=="__main__":
    W,s=sys.argv[1:3]; loose=len(sys.argv)>3; locus.W=W; Z=np.load(W+"/locus.npz"); P=np.load(f"{W}/{s}.npz")["P"].astype(float)[:,[0,1,2,2,3,0]]; P=P[cuts(len(P))]*158.11/128
    if loose: P=P+np.random.default_rng(5).uniform(-.5,.5,(len(P),1,3))*158.11/128
    x=(P+Z["o"])@Z["M"]; name=s+("-loose" if loose else ""); F=np.load(W+"/locus-mean.npy"); S=[]; M0=None                 # into red, green, blue of copy 1
    for k in range(8):
        g=np.concatenate([groups(raw(f"series/locus-{2*k+e}"),1).mean(1) for e in (0,1)]); R,ca,cb,_=turn(F,g); o=[0,4,2,3,1,5] if np.linalg.det(R)<0 else [0,1,2,3,4,5]; y,sp=encode(f"v-{name}-{k}",((x-ca)@R.T+cb)[:,o].reshape(-1,3),2.66,40); size=os.path.getsize(f"{W}/v-{name}-{k}.webm"); os.remove(f"{W}/v-{name}-{k}.webm")
        # o: mirrored copies go round the other way, as in LOCUS
        z=y.reshape(-1,6,3)[:,o]; M0=z.mean(1) if k==0 else M0; R,ca,cb,e=turn(M0,z.mean(1)); S.append((z-cb)@R+ca); print("copy",k+1,"%.0f kbit a second, spread inside a frame %.2f, miss %.2f"%(size*8/(len(y)/30)/1000,sp,e),flush=True)
    f=np.mean(S,0); f=np.stack([f[:,0],f[:,1],f[:,2:4].mean(1),f[:,4]],1); np.savez(f"{W}/v-{name}.npz",P=(f@Z["M"].T-Z["o"]).astype(np.float32)); print("frames",len(y),"done")
