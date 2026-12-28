"""The sample's values over the values of every sound of ⊕BELT and ⊕RATE with a known clock. python -B values_all.py"""
from values import *; import csv
y=np.load(W/"sample2.npy") if (W/"sample2.npy").exists() else np.load(W/"sample.npy"); F=375.84; best=max(((abs(read(y,FS,8*F,p/8/F,2600,1503)[int(94*8):int(190*8)]).max(),p) for p in np.arange(0,1,.125))); v=read(y,FS,8*F,best[1]/8/F,2600,1503)
def out(z): z=z[:len(z)//8*8].reshape(-1,8); z=z-np.stack([np.convolve(np.pad(c,30,mode="edge"),np.ones(61)/61,"valid") for c in z.T],1); return z.ravel()
V=[(a,(lambda w:w/np.sqrt(w@w))(out(v[a:a+600]))) for a in (740,1040,1400,1700,2000)]
S=[r for s in ("BE","RATE") for r in csv.DictReader(open(P/f"analysis/sn-clock/verdict-{s}.tsv"),delimiter="\t") if r["clock"]=="1"]; print(len(S),"sounds with a clock"); cur=None; R=[]
for r in sorted(S,key=lambda r:r["track"]):
    if r["track"]!=cur: cur=r["track"]; x=decode(path(cur))
    a=max(0,float(r["start"])-.5); s=x["LR".index(r["side"])][int(a*SR):int((float(r["start"])+float(r["length"])+.5)*SR)].astype(np.float32); f=float(r["rate"]); n=int(len(s)/SR*f)-4
    for pb in (0,.5):
        B=read(s,SR,f,pb/f,n,f/2); B=B-np.convolve(np.pad(B,(240,240),mode="edge")[:n+480],np.ones(481)/481,"valid")
        for a0,w in V:
            if n<620: continue
            for d in (1,-1): m=np.correlate(B,w[::d],"valid"); q=np.cumsum(np.r_[0,B*B]); e=np.sqrt(np.maximum(q[600:]-q[:-600],1e-12)); m=m[:len(e)]/e; i=int(m.argmax()); R.append((float(m[i]),d,cur+r["side"],round(a+i/f,2),f,a0))
for d,nm in ((1,"forwards"),(-1,"backwards")): print(nm,"highest:"," | ".join("%.2f %s %.2f s at %.0f values, part %d"%(q[0],q[2],q[3],q[4],q[5]) for q in sorted([q for q in R if q[1]==d],reverse=True)[:8]),"; over .4:",sum(q[0]>.4 for q in R if q[1]==d))
