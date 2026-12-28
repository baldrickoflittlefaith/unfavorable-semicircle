"""Does the coding of the sound make the click every 13 blocks? Marks in CHECKS.txt.   python -I -B opus13.py WORKFOLDER > opus13.txt"""
import sys, os, numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+"/../numbered-files"]; os.environ["NUMBA_CACHE_DIR"]=sys.argv[1]
from common import *; import lib
W=sys.argv[1]; x=np.memmap(W+"/lock.f32","<f4","r").reshape(-1,2)[:,1]
def click(y,ms,b):
    R=lib.track(np.asarray(y,"f4"),int(round(48000*ms/10))); best=(0,1)
    for share in (.01,.001):
        q=lib.comb(R[0],share,1,30)
        if q is not None: j=int(q[5].argmax()); best=max(best,(float(q[5][j]),q[1][j]*ms/1000))
    return "%.4f s = %.2f blocks (score %.0f)"%(best[1],best[1]*48000/b,best[0])
def opus(y,rate):
    p=W+"/o13"; np.stack([y*0,y],1).astype("<f4").tofile(p+".in"); os.system(f"ffmpeg -nostdin -v error -y -f f32le -ar 48000 -ac 2 -i {p}.in -c:a libopus -b:a {rate}k {p}.webm </dev/null && ffmpeg -nostdin -v error -y -i {p}.webm -f f32le {p}.f32 </dev/null"); return np.fromfile(p+".f32","<f4").reshape(-1,2)[:,1]
print("LOCK, 870 to 1,042 s, one block held throughout:",*(f"{ms} ms: {click(np.array(x[870*48000:1042*48000]),ms,B)}" for ms in (9.7,10.3)),sep="\n   ",flush=True)
s=870*48000; m=np.mean([np.interp(s+i*B+np.arange(11816),np.arange(s,s+int(700*B)+11820),x[s:s+int(700*B)+11820]) for i in range(0,700,7)],0)        # the held block, mean of 100
for b in (B,11700.):
    y=np.interp((np.arange(int(b*700))%b)*B/b,np.arange(len(m)),m).astype("f4")
    for nm,z in (("not coded",y),("Opus, 128 kbit/s",opus(y,128)),("Opus, 96 kbit/s",opus(y,96))): print(f"our repeated block of {b:.1f} samples, {nm}:",*(f"{ms} ms: {click(z,ms,b)}" for ms in (9.7,10.3)),sep="\n   ",flush=True)
