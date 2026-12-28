"""Fingerprint: the rows of the sound along its time (likeness with itself 1 to 24 values away, both sides, once a second of sound), slid along the same map of every held file. Needs no exact values.
python -I -B fingerprint.py CORPUS OUT READINGS SMALLEST_FILE    READINGS of u8s (bytes, sides in turn) u8m (one side only) w16 (16 bit, sides in turn)"""
import sys,os,numpy as np
from scipy.fft import rfft,irfft
W=os.environ.get("SCRATCH",os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/work")+"/relock-file"; SR=44100; K=24; NW=3050; HP=31
def rows(X):
    """X: windows x values, freed of slow change and of the top tenth of the pitches, as the sound is"""
    n=X.shape[1]; F=rfft(X-X.mean(1,keepdims=True),2*n,axis=1); k=np.arange(F.shape[1])/n/2; g=((k>.03)&(k<.45)).astype("f4"); p=np.abs(F)**2*g; r=irfft(p,2*n,axis=1)[:,:K+1]; return np.where(r[:,:1]>n*2.,r[:,1:]/np.maximum(r[:,:1],1e-9),0).astype("f4"),r[:,0]/n
def sound():
    h=np.load(W+"/h.npy",mmap_mode="r"); T=SR/2773.; o=[]; m=2773; S=len(h)//SR-1
    for c in (0,1): o.append(rows(np.stack([np.interp(s*SR+np.arange(m)*T,np.arange(s*SR,(s+1)*SR+2),h[s*SR:(s+1)*SR+2,c])*100 for s in range(S)]))[0])
    return np.concatenate(o,1)
def base(M): return M-np.array([np.sinc(.9*k) for k in range(1,K+1)]*(M.shape[1]//K))[None]*0
def slide(A,B):
    """best likeness of map A (sound part) anywhere in map B, all columns centred on the part's own mean"""
    n=len(A); 
    if len(B)<n: return 0,0
    a=A-A.mean(0); N=int(2**np.ceil(np.log2(len(B)+n))); fa=np.conj(rfft(a,N,axis=0)); fb=rfft(B,N,axis=0); num=irfft((fa*fb).sum(1),N)[:len(B)-n+1]; c1=np.r_[np.zeros((1,B.shape[1])),np.cumsum(B,0)]; c2=np.r_[0,np.cumsum((B**2).sum(1))]; var=(c2[n:]-c2[:-n])-((c1[n:]-c1[:-n])**2).sum(1)/n; r=num/np.sqrt(np.maximum(var,.02*(a**2).sum())*(a**2).sum()); i=int(r.argmax()); return float(r[i]),i
if __name__=="__main__":
    S=sound(); np.save(W+"/rows.npy",S); PART=((375,470),(560,720),(1015,1210)); D=np.memmap(sys.argv[1]+".bin","u1","r"); out=open(sys.argv[2],"w"); jobs=[tuple(map(int,l.split("\t")[:2])) for l in open(sys.argv[1]+".tsv")]
    for k,(a,z) in enumerate(jobs):
        if z<int(sys.argv[4]): continue
        for rd in sys.argv[3].split(","):
            st={"u8s":2,"u8m":1,"w16":4}[rd]; best=[]
            for tempo in (.95,1.0,1.05):
                hop=int(NW*tempo); n=z//st//hop
                if n<95: continue
                n=min(n,40000); d=D[a:a+n*hop*st].reshape(n,hop,st); ch=[]
                for c in ((0,1) if st>1 else (0,)):
                    x=(d[:,:2773,c].astype("f4")-128) if st<4 else ((d[:,:2773,2*c+1].astype("i1").astype("f4"))+d[:,:2773,2*c]/256.); ch.append(rows(x)[0])
                B=np.concatenate(ch if len(ch)==2 else ch*2,1)
                for w,BB in (("fwd",B),("back",B[::-1])): best+= [(*slide(S[p:q],BB),w,tempo,p) for p,q in PART]
            if best:
                t=[max([b for b in best if b[4]==p[0]]) if any(b[4]==p[0] for b in best) else (0,0,"",0,0) for p in PART]; out.write("%d\t%d\t%s\t"%(k,z,rd)+"\t".join("%.3f %d %s %.2f"%x[:4] for x in t)+"\n"); out.flush()
