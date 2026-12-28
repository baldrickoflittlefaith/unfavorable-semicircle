"""Controls of Q2 in CHECKS.txt: stretches of held files, played as LOCK's right channel would have been, are read from the sound and looked for in the file.
  python -I -B controls.py WORKFOLDER FILE ... > controls.txt        Files are read as data, never run."""
import sys, os, numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *; from scipy.signal import lfilter; import ctypes
W=sys.argv[1]; T=Tools(W); D=T.q.decode; N=6460-FIRST
def sound(d,path):
    n=int(len(d)*P); y=np.interp(np.arange(n)/P,np.arange(len(d)),d).astype("f4"); y=np.r_[np.zeros(int(15*P),"f4"),y]; np.stack([y*0,y],1).astype("<f4").tofile(path+".in")
    os.system(f"ffmpeg -nostdin -v error -y -f f32le -ar 48000 -ac 2 -i {path}.in -c:a libopus -b:a 128k {path}.webm </dev/null && ffmpeg -nostdin -v error -y -i {path}.webm -f f32le {path}.f32 </dev/null")
def best(L,a,least,offs=range(33)):
    r=[]
    for o in offs:
        c,q,_=T.file(a,o)
        for bk in (0,1): F=T.back(c,q) if bk else (c,q); z=T.place(L,F,least); r.append((z,o,bk,len(c)))
    return max(r,key=lambda t:t[0][0]),max(r,key=lambda t:t[0][5])
if __name__=="__main__":
    g=np.random.default_rng(11); tab={k:[0,0,0] for k in (1,2,3,4,8)}; low={k:[] for k in tab}
    for f in sys.argv[2:]:
        a=np.fromfile(f,"u1"); nm=os.path.basename(f)
        for t in range(5):
            m=N+FIRST; at=int(g.integers(0,max(1,len(a)-33*m))); b=a[at:at+33*m]; n=len(b)//33; bk=int(t%2); d=np.zeros(n*160,"<i2"); b=np.ascontiguousarray(b[:33*n]); D(ptr(b),ctypes.c_long(n),ptr(d)); d=d[::-1] if bk else d
            sound(lfilter([1,-1],[1,-.9816],d/32768.),W+"/ctl"); c,q=heard(W+"/ctl.f32"); L0=(c[FIRST:n],q[FIRST:n]); o0=at%33; line=f"{nm[:28]:28s} byte {at:9d} {'backwards' if bk else 'forwards '} changes {int(L0[0].sum()):4d} silent {L0[1].mean():.2f}"
            for k in tab:
                w=len(L0[0])//k; s=int(g.integers(0,len(L0[0])-w+1)); L=(L0[0][s:s+w].copy(),L0[1][s:s+w].copy())
                if L[0].sum()<8: tab[k][2]+=1; line+=f" | 1/{k} too empty"; continue
                zJ,zC=best(L,a,len(L[0])//3 if k==1 else len(L[0])); ok=[]
                for z,o,bb,M in (zJ,zC):
                    p=z[1] if z is zJ[0] else z[6]; first=o+33*(M-1-p) if bb else o+33*p; true=at+33*(n-1-FIRST-s) if bk else at+33*(FIRST+s); ok.append(bb==bk and abs(first-true)<=33)
                J,C=zJ[0][0],zC[0][5]; hit=(ok[0] and J>=.5) or (ok[1] and C>=.5); tab[k][0]+=hit; tab[k][1]+=1; low[k].append(J if ok[0] else 0); line+=f" | 1/{k} J {J:.2f}{'' if ok[0] else ' wrong place'} C {C:.2f}{'' if ok[1] else ' wrong place'}"
            print(line,flush=True)
    for k in tab: print(f"1/{k} of LOCK's length ({N//k} blocks, {N//k*33} bytes): found at the true place with J or C 0.5 or more {tab[k][0]} of {tab[k][1]}, too empty {tab[k][2]}; J at the true place, middle {np.median(low[k]) if low[k] else 0:.2f}")
