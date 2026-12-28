"""A1: same speed. python wavetest.py LIST PART PARTS OUT : 10 s pieces of the three recordings (and at six other fixed speeds, every second piece) over every soundtrack, forwards and backwards.
Row: soundtrack, side (L, R, D = right less what the left predicts), piece, speed, direction, score, place s."""
from lib import *; import time; from scipy.signal import resample_poly
SP=tuple(map(float,os.environ["SPEEDS"].split(","))) if os.environ.get("SPEEDS") else (1,1.6,2,2.205,4.41,8.82,9.6); T=[]
def pieces(x,nm,q,every=1,L=NP):
    n=len(x); x=np.pad(x,(0,max(0,NP*2-n))); y=irfft(flat(rfft(x),len(x)),len(x)); y=env(y,.05*y[:n].std()); y[n:]=0
    for i in range(0,max(1,n-L//2),L*every): s=y[i:i+L].astype(np.float32); T.append((nm+"@%.1f"%(i/R*q),q,s/np.linalg.norm(s)))
if __name__=="__main__":
    for nm in ("long","early","late"):
        x=recording(nm)
        for q in SP: pieces(resample(x,int(round(len(x)/8820/q*R))),nm,q,1 if q in (1,2.0503) else 2)
    def dec(f,a,d): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ss",str(a),"-t",str(d),"-ac","1","-ar",str(R),"-f","f32le","-"],capture_output=True).stdout,np.float32)
    for i in (38,60,50,30): pieces(dec(P+"analysis/depth/sounds/%03d.flac"%i,.13,2.1),"control-DEPTH%d"%i,1)
    pieces(dec(P+"archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐ROOT.webm",14000,10),"control-ROOT",1)
    TF=[rfft(np.stack([t[2],t[2][::-1]]),N).conj() for t in T]; print(len(T),"pieces",flush=True); L=[l.rstrip("\n").split("\t") for l in open(sys.argv[1])]; a,b=int(sys.argv[2]),int(sys.argv[3]); o=open(sys.argv[4],"a"); done={l.split("\t")[0] for l in open(sys.argv[4])}; t0=time.time()
    for r in L[a::b]:
        k=r[0]
        while not os.path.exists(W+"f/%s.npz"%k): time.sleep(20)
        if k in done: continue
        z=np.load(W+"f/%s.npz"%k); ch,use=int(z["ch"]),int(z["use"]); x=np.memmap(W+"w/%s.f32"%k,np.float32,"r").reshape(-1,ch) if os.path.getsize(W+"w/%s.f32"%k) else np.zeros((0,ch)); B={}; snd=0
        for i in range(0,max(len(x)-NP//2,1),HOP):
            g=np.array(x[i:i+N,:use],np.float32); g=np.pad(g,((0,N-len(g)),(0,0))); S=[("L",clean(g[:,0]))]
            if use==2: S+=[("R",clean(g[:,1])),("D",clean(residue(g[:,0],g[:,1])) if min(g[:,0].std(),g[:,1].std())>1e-5 else None)]
            for c,y in S:
                if y is None: continue
                snd+=1; e=np.cumsum(np.r_[0.,y.astype(float)**2]); e=np.r_[e[NP:]-e[:-NP],np.full(NP-1,1e12)][:N]; e=1/np.sqrt(np.maximum(e,.02*NP)).astype(np.float32); X=rfft(y)
                for j,t in enumerate(TF):
                    s=np.abs(irfft(X*t,N)); s*=e; m=s.argmax(1)
                    for d in (0,1):
                        v=float(s[d,m[d]])
                        if v>B.get((c,j,d),(0,))[0]: B[c,j,d]=(v,(i+int(m[d]))/R)
        if not B: o.write(f"{k}\t-\tsilent\t0\tf\t0\t0\n")
        for (c,j,d),(v,p) in B.items(): o.write("%s\t%s\t%s\t%g\t%s\t%.4f\t%.4f\n"%(k,c,T[j][0],T[j][1],"fb"[d],v,p))
        o.flush(); print(k,"%d blocks, %.0f s"%(snd,time.time()-t0),r[4][-40:],flush=True)
