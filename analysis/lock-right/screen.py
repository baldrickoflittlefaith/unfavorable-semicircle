"""D2 of CHECKS.txt: does a file's pattern of good GSM frames (first four bits 0xD, every 33 bytes) fit the pattern of changes in LOCK's right channel?
  python3 -I -B analysis/lock-right/screen.py LOCK.f32 FILE... > analysis/lock-right/screen.txt      (LIST.txt after -l reads names from a list)"""
import sys, os, numpy as np, scipy.fft as sfft
B=11815.4; P=B/160; EDGE=15; QUIET=.02; FIRST=140
def pattern(path):
    x=np.fromfile(path,"<f4").reshape(-1,2)[:,1].astype(float); c=np.concatenate([[0],np.cumsum(x)]); e=np.arange(EDGE*P,len(x),P); v=np.diff(np.interp(e,np.arange(len(c)),c))/P
    v[1:]-=.9535*v[:-1]; v=np.convolve(v,np.ones(3)/3,"same"); n=len(v)//160; b=v[:n*160].reshape(n,160); E=np.sqrt((b*b).sum(1)); q=E<QUIET; out=np.zeros(n,"f4")
    for i in range(1,n): out[i]=0 if q[i] and q[i-1] else 1 if q[i]!=q[i-1] else float((b[i]*b[i-1]).sum()/(E[i]*E[i-1])<.7)
    return out
def screen(r,b,cut=None):
    """best (phi, offset, direction, first frame, frames of overlap); the file may stick out at either end, but must cover at least a third"""
    n=len(r); r0=r-r.mean(); best=(0,)
    a=np.frombuffer(b,np.uint8)
    for o in range(33):
        g=(a[o::33]>>4==13).astype("f4"); m=len(g)
        if m<n//3: continue
        L=sfft.next_fast_len(m+2*n,real=True); G=np.concatenate([np.zeros(n,"f4"),g,np.zeros(n,"f4")]); on=np.concatenate([np.zeros(n),np.ones(m),np.zeros(n)]); G1=sfft.rfft(G,L); O1=sfft.rfft(on.astype("f4"),L)
        for back in (0,1):
            q=r[::-1] if back else r                                                      # q[k] is about frame start+k
            if back: q=np.concatenate([[0],q[:-1]])                                       # backwards, the change comes at the far side of the frame that is held
            f=lambda w,S: sfft.irfft(S*np.conj(sfft.rfft(w,L)),L)[:m+n]
            c=np.concatenate([[0],np.cumsum(G)]); C=np.concatenate([[0],np.cumsum(on)]); N=C[n:n+m+n]-C[:m+n]; sg=c[n:n+m+n]-c[:m+n]
            sr=f(q,O1); srg=f(q,G1); ok=(N>n/3)&(sg>8); num=N*srg-sr*sg; den=np.sqrt(np.maximum((N*sr-sr**2)*(N*sg-sg**2),1)); phi=np.where(ok,num/den,0); i=int(phi.argmax())
            if phi[i]>best[0]: best=(float(phi[i]),o,"backwards" if back else "forwards",i-n,int(N[i]))
    return best
if __name__=="__main__":
    r=pattern(sys.argv[1])[FIRST:]; print(len(r),"blocks from block",FIRST,"on,",int(r.sum()),"changes",flush=True); f=sys.argv[2:]
    if f[0]=="-l": f=[l.rstrip("\n") for l in open(f[1])]
    g=np.random.default_rng(0)
    for k,p in enumerate(f):
        try: b=open(p,"rb").read()
        except OSError: continue
        s=screen(r,b); print("%.3f"%s[0],*s[1:],p.split("/")[-1],len(b),flush=True)
        if k<2: a=np.frombuffer(b,np.uint8); print("   shuffled %.3f"%screen(r,a[g.permutation(len(a))].tobytes())[0], " blocks of 1024 bytes shuffled %.3f"%screen(r,a[:len(a)//1024*1024].reshape(-1,1024)[g.permutation(len(a)//1024)].tobytes())[0],flush=True)
