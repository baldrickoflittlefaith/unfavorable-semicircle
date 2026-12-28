"""Lays short pieces of the restored sound on files, as data only. python -I -B seek.py LIST OUT [pieces.npy]   LIST: one path a line. Prints scores and the file's number in the list, never its contents."""
import sys,os,numpy as np
from scipy.fft import rfft,irfft
W=os.environ.get("SCRATCH",os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/work")+"/relock-file"
P=np.load(sys.argv[3] if len(sys.argv)>3 else W+"/pieces.npy")            # pieces x sides x phases x values, on the clock of the values
np_,ns,nf,m=P.shape; HP=31
def hp(v): c=np.cumsum(np.r_[np.zeros(HP//2+1,"f8"),v,np.zeros(HP//2,"f8")]); return (v-(c[HP:]-c[:-HP])/HP).astype("f4")
def law(mu):
    b=np.arange(256)
    if mu: u=~b&255; s=u&128; e=(u>>4)&7; f=u&15; x=((f*8+132)<<e)-132; return np.where(s,-x,x).astype("f4")
    a=b^0x55; s=a&128; e=(a>>4)&7; f=a&15; x=np.where(e==0,f*16+8,(f*16+264)<<np.maximum(e-1,0)); return np.where(s,x,-x).astype("f4")
B=np.arange(256); T={"u8":(B-128.).astype("f4"),"s8":np.where(B>127,B-256.,B).astype("f4"),"alaw":law(0),"ulaw":law(1)}
def streams(d):
    for nm,t in T.items():
        yield nm+"/1.0",t[d]
        for o in (0,1): yield nm+"/2.%d"%o,t[d[o::2]]
    for o in (0,1):
        n=(len(d)-o)//2; q=d[o:o+2*n].reshape(-1,2).astype("f4")
        for nm,hi,lo in (("le16",1,0),("be16",0,1)):
            h=q[:,hi]; h=np.where(h>127,h-256,h)*256+q[:,lo]; yield nm+"/2.%d"%o,h
            for k in (0,1): yield nm+"/4.%d"%(o+2*k),h[k::2]
Q=P.reshape(-1,m); Q=np.concatenate([Q,Q[:,::-1]]); Q=np.stack([hp(np.r_[np.zeros(0),q]) for q in Q]); Q-=Q.mean(1,keepdims=True); Q/=np.sqrt((Q**2).sum(1,keepdims=True)); N=2**18; F=np.conj(rfft(Q,N,axis=1)); BL=N-m
def lay(v):
    v=hp(v); best=np.zeros(len(Q),"f4"); at=np.zeros(len(Q),"i8"); full=v.std()
    for s in range(0,max(1,len(v)-m),BL):
        x=v[s:s+N]; 
        if len(x)<m+8 or x.std()<1e-3: continue
        c=np.r_[0,np.cumsum(x.astype("f8")**2)]; e=np.sqrt(np.maximum(c[m:]-c[:-m],m*(.05*full)**2)).astype("f4"); G=rfft(x,N); n=len(e)
        for a in range(0,len(Q),16):
            r=irfft(F[a:a+16]*G,N,axis=1)[:,:n]/e; i=r.argmax(1); z=r[np.arange(len(r)),i]; w=z>best[a:a+16]; best[a:a+16]=np.where(w,z,best[a:a+16]); at[a:a+16]=np.where(w,i+s,at[a:a+16])
    return best,at
if __name__=="__main__":
    out=open(sys.argv[2],"a")
    for k,f in enumerate(open(sys.argv[1]).read().split("\n")):
        if not f: continue
        d=np.fromfile(f,"u1"); 
        for nm,v in streams(d):
            b,a=lay(v); b=b.reshape(2,np_,ns,nf); a=a.reshape(2,np_,ns,nf)
            for w in (0,1):
                t=b[w].max(2); j=b[w].argmax(2); pos=np.take_along_axis(a[w],j[:,:,None],2)[:,:,0]
                out.write("%d\t%d\t%s\t%s\t%.3f\t%d\t%s\t%s\n"%(k,len(d),nm,("fwd","back")[w],t.max(),(t>.5).sum()," ".join("%.2f"%q for q in t.ravel())," ".join(map(str,pos.ravel())))); 
        out.flush()
