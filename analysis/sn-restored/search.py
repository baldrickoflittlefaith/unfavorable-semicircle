"""Step 2. Pieces of the restored soundtracks laid over the references at every quarter semitone. python -B search.py real|back|plant [part/parts]
 s = speed in the soundtrack over the speed in the reference. Stage 1: 60 to 1,200 Hz; stage 2: 60 to 2,300 Hz with 1.5% off as a check."""
from lib import *; import time
MODE=sys.argv[1] if len(sys.argv)>1 else ""; part,parts=(int(v) for v in (sys.argv[2] if len(sys.argv)>2 else "0/1").split("/")); z=np.load(W/"emph.npz"); emph=lambda q:np.interp(q,z["f"],z["e"],right=0)
F1=FS/2; NF=4096; CUT=.36; LENS=(.3,.2,.15,.1)
def piece(x,a,L,back=False,top=1200,fs=FS):
    "a piece with the emphasis, taken from a wider surrounding"
    i=int(a*FS); m=400; u=x[max(0,i-m):i+int(L*FS)+m]; y=shape(u,lambda q:emph(q)*(q<=top)); o=min(i,m); y=y[o:o+int(L*FS)]; y=y[::-1] if back else y; return y if fs==FS else y[::2]
def rules(y,fs):
    """detail: width of the spectrum, share of the time, likeness to itself moved, and backwards"""
    y=y-y.mean(); n=2*len(y); p=np.convolve(abs(np.fft.rfft(y,n))**2,np.ones(5)/5,"same"); bw=p.sum()**2/(p**2).sum()*fs/n; w=int(.005*fs); e=np.convolve(y*y,np.ones(w)/w,"valid"); sh=e.sum()**2/(e**2).sum()/len(e); r=[]
    for d in range(int(.002*fs),len(y)//2): r.append(abs(np.corrcoef(y[d:],y[:-d])[0,1]))
    c=np.fft.irfft(np.fft.rfft(y,2*n)**2,2*n)/(y@y); return bw,sh,max(r),abs(c).max()
ok=lambda q:q[0]>=150 and q[1]>=.4 and q[2]<.4 and q[3]<.4
class Pool:
    "references, spectra up to what the slowest speed needs"
    def __init__(s,X,fs0,N0):
        s.fs0,s.N0=fs0,N0; s.n=np.array([min(len(x),N0-400) for x in X]); s.F=np.zeros((len(X),min(N0//2+1,int(18500/fs0*N0)+1)),np.complex64)
        for i,x in enumerate(X): x=np.asarray(x[:s.n[i]],np.float32); x=x-x.mean(); s.F[i]=sf.rfft(x/(x.std()+1e-9),N0)[:s.F.shape[1]]
    def wave(s,i,sp,top,fs,E=None):
        "reference i at speed sp, emphasised as the soundtrack is, at fs"
        df=s.fs0/s.N0; K=min(s.F.shape[1],int(top/sp/df)+2); M=1<<int(np.ceil(np.log2(16*K))); G=s.F[i][:K]*(emph(np.arange(K)*df*sp)*(np.arange(K)*df*sp<=top)).astype(np.float32) if E is None else s.F[i][:K]*E; y=sf.irfft(G,M)*(M/s.N0); m=int(s.n[i]/s.fs0/sp*fs); t=np.arange(m)/fs*sp*s.fs0*(M/s.N0); j=t.astype(int); g=(t-j).astype(np.float32); j=np.minimum(j,M-2); return y[j]*(1-g)+y[j+1]*g
def main():
    S=pickle.load(open(W/"pieces.pkl","rb")); K=pickle.load(open(W/"refs.pkl","rb")); TR={k:np.load(W/f"rest-{k}.npy") for k in BRO}
    if MODE=="plant": PL=pickle.load(open(W/"plants.pkl","rb")); S=PL["S"]
    get=lambda q:q["x"] if "x" in q else TR[q["k"]]["LR".index(q["side"])]
    I=[]; Y1=[]; dt=[]
    for i,q in enumerate(S):
        y=piece(get(q),q["a"],q["L"],MODE=="back",1200,F1); r=rules(y,F1)
        if ok(r): I.append(i); Y1.append(y)
    print(MODE,len(S),"pieces,",len(I),"pass the rules",flush=True); B={L:[j for j,i in enumerate(I) if S[i]["L"]==L] for L in LENS}; T={}
    for L in LENS:
        a=[]; 
        for j in B[L]: y=Y1[j]-Y1[j].mean(); a.append(y/np.sqrt(y@y))
        T[L]=sf.rfft(np.array(a,np.float32),NF).conj().astype(np.complex64) if a else np.zeros((0,NF//2+1),np.complex64)
    src=[("BE",[i for i,k in enumerate(K) if k["k"][:2]=="BE"],1.,(0.,.135)),("RA",[i for i,k in enumerate(K) if k["k"]=="RATE"],1.132,(0.,))]; H=[]; t0=time.time()
    pools=[(ids,Pool([K[i]["x"] for i in ids],SR,32768),b,o,"ref") for nm,ids,b,o in src]
    A=pickle.load(open(W/"pieces.pkl","rb")); own=[np.array(TR[q["k"]]["LR".index(q["side"])][int(q["a"]*FS):int((q["a"]+min(q["d"],.5))*FS)]) for q in A]; pools.append((list(range(len(A))),Pool(own,FS,4096),1.,(0.,),"own"))
    jobs=[(pi,st+o) for pi,p in enumerate(pools) for o in p[3] for st in (np.arange(-36,24.01,.25) if p[4]=="ref" else np.arange(0,19.01,.25))]
    for pi,st in jobs[part::parts]:
        ids,Pq,base,_,kind=pools[pi]; sp=2**(st/12); E=None; w=[Pq.wave(i,sp*base,1200,F1)[:int(1.6*F1)] for i in range(len(ids))]; at=np.cumsum([0]+[len(v) for v in w]); y=np.concatenate(w); y=y/y.std(); cs=np.cumsum(np.r_[0,y.astype(float)**2]); c1=np.cumsum(np.r_[0,y.astype(float)])
        for L in LENS:
            if not B[L]: continue
            n=int(L*F1); hop=NF-n+1; iv=cs[n:]-cs[:-n]-(c1[n:]-c1[:-n])**2/n; iv=np.where(iv>.05*n,1/np.sqrt(np.maximum(iv,1e-9)),0).astype(np.float32); nb=int(np.ceil(len(iv)/hop)); yy=np.pad(y,(0,nb*hop+NF-len(y))); ivp=np.pad(iv,(0,nb*hop-len(iv)))
            for b0 in range(0,nb,64):
                bl=range(b0,min(nb,b0+64)); D=sf.rfft(np.stack([yy[b*hop:b*hop+NF] for b in bl]),axis=1); V=np.stack([ivp[b*hop:(b+1)*hop] for b in bl])
                for c,j in enumerate(B[L]):
                    r=sf.irfft(D*T[L][c],NF)[:,:hop]*V; m=r.max(1)
                    for u in np.flatnonzero(m>CUT): a=bl[u]*hop+int(r[u].argmax()); i=int(np.searchsorted(at,a,"right")-1); H.append((I[j],kind,ids[i],st,sp*base,(a-at[i])/F1*sp*base,float(m[u])))
        print("%s %+.3f st, %d hits, %.0f s"%(kind+str(pi),st,len(H),time.time()-t0),flush=True)
    # stage 2
    best={}
    for h in sorted(H,key=lambda h:-h[6]): best.setdefault((h[0],h[1],h[2],round(h[3]*2)),h)
    cnt={}; H=[]
    for h in best.values():
        cnt[h[0]]=cnt.get(h[0],0)+1
        if cnt[h[0]]<=60: H.append(h)
    out=[]; PP={}
    for ids,Pq,base,_,kind in pools:
        for a,i in enumerate(ids): PP[kind,i]=(Pq,a)
    for i,kind,ref,st,sp,off,l1 in H:
        q=S[i]
        if kind=="own":
            v=A[ref]
            if MODE!="plant" and st==0 and v["k"]==q["k"] and v["side"]==q["side"] and abs(v["a"]-q["a"])<.05: continue
        y=piece(get(q),q["a"],q["L"],MODE=="back",2300); y=y-y.mean(); y=y/np.sqrt(y@y); Pq,a=PP[kind,ref]; res=[]
        for e in (0,-.002,-.001,.001,.002,-.015,.015):
            w=Pq.wave(a,sp*(1+e),2300,FS); n=len(y)
            if len(w)<n: res.append(0); continue
            N=sf.next_fast_len(len(w)+n,real=True); c=sf.irfft(sf.rfft(w,N)*sf.rfft(y,N).conj(),N)[:len(w)-n+1]; cs=np.cumsum(np.r_[0,w.astype(float)**2]); en=cs[n:]-cs[:-n]; r=np.where(en>.02*en.max(),c/np.sqrt(np.maximum(en,1e-9)),0); res.append(float(r.max()))
        out.append((i,kind,ref,st,sp,off,l1,max(res[:5]),max(res[5:])))
    pickle.dump(dict(S=S,I=I,out=out),open(W/f"hits-{MODE}-{part}of{parts}.pkl","wb")); print("done",len(out),"places; stage 2 >= .5:",sum(o[7]>=.5 for o in out),"%.0f s"%(time.time()-t0))
if __name__=="__main__": main()
