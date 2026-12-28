"""Known lines, compressed like BROTHER, read and assigned.   PY -B analysis/bar-digits/control.py SOURCE WORK trial|count > analysis/bar-digits/control-....txt"""
import sys,os,subprocess,ctypes,numpy as np; sys.path.insert(0,"analysis/bar-digits"); from measure import *; import draw
SRC,W,PH=sys.argv[1:4]; NAMES=["digits","hex","lower","binary"]
def library():
    L={}
    for k in draw.SETS:
        a=[np.load(f"{W}/lib-{p}.npz") for p in(0,1)]; L[k]=(np.concatenate([z[k+"_t"] for z in a]).astype(np.float32),np.concatenate([z[k+"_k"] for z in a]))
    return L
so=ctypes.CDLL(W+"/score.so"); P=lambda a:a.ctypes.data_as(ctypes.c_void_p)
def score(T,R):
    T=np.ascontiguousarray(T[:,:,:4],np.float32); R=np.ascontiguousarray(R,np.float32); m=len(T); S,C,J,O=[np.zeros(m,np.float32) for _ in range(4)]; p=np.zeros(m,np.int32); so.score(P(T),m,T.shape[1],P(R),len(R),P(S),P(C),P(p),P(J),P(O)); return S,C,p,J,O
def squeeze(y,path,rate="8500",hold=30):
    raw=np.repeat(np.asarray(y).clip(0,255).round().astype(np.uint8),hold,0); u=bytes([128])*1250; f=path+".webm"
    subprocess.run(["nice","ffmpeg","-nostdin","-y","-v","error","-threads","1","-f","rawvideo","-pix_fmt","yuv420p","-s","50x50","-r","30","-i","pipe:0","-c:v","libvpx","-b:v",rate,"-qmin","4","-qmax","56","-quality","good","-cpu-used","1","-g","128","-auto-alt-ref","0","-threads","1",f],input=b"".join(x.tobytes()+u for x in raw),check=True)
    a=np.frombuffer(subprocess.run(["nice","ffmpeg","-nostdin","-v","error","-threads","1","-i",f,"-map","0:v:0","-fps_mode","passthrough","-pix_fmt","yuv420p","-f","rawvideo","-"],stdin=subprocess.DEVNULL,stdout=subprocess.PIPE).stdout,np.uint8).reshape(-1,3750)[:,:2500].reshape(-1,50,50); b=os.path.getsize(f)/len(raw); os.remove(f)
    return (a[:len(a)//hold*hold].reshape(-1,hold,50,50)[:,8:28].mean(1)*64+.5).astype(np.uint16),b
def make(kind,rng,F,L,n=1500):
    "frames before compression, and what was drawn"
    bars=(np.asarray(Y[rng.choice(len(Y),n,replace=False),:38],np.float32)/64>125.5).sum(1); y=np.full((n,50,50),16.,np.float32); y[:,:38]=np.where(np.arange(38)[::-1][None,:,None]<np.maximum(bars,1)[:,None],235,16)
    con=float(rng.uniform(150,216)); pol=int(rng.integers(0,2))
    if kind=="random": T=rng.uniform(47,232,(10,4)); a=rng.integers(0,10,(n,10)); v=T[a].reshape(n,10,2,2).transpose(0,2,1,3).reshape(n,2,20); y[:,39:41,:20]=v; return y,dict(fi=-1,what="random patterns",con=0,T=T)
    fi,em,sm,bx,sh=map(int,L[kind][1][rng.integers(len(L[kind][1]))]); sg=draw.SETS[kind]; a=draw.lines(sg,n,int(rng.integers(1e9))); o,ln=draw.shrink(F[fi],em,sm,bx,sh,sg,a)
    x=np.arange(draw.COLS)[None]; box=np.clip(ln[:,None]-x,0,1)[:,None]; lev=232-con*((1-o) if pol else o); y[:,39:41,:draw.COLS]=16+(lev-16)*box; return y,dict(fi=fi,what=f"{os.path.basename(F[fi]).split('.')[0]} {em} px, {'smooth' if sm else 'unsmoothed'}, {draw.BOX[bx]}, {draw.SHRINK[sh]}, contrast {con:.0f}, {'light on dark' if pol else 'dark on light'}",con=con)
def shared(t,c,p,R,n):
    "S and the shares together"
    v=232-c*(1-t[:,:4] if p else t[:,:4]); g=((v[:,None]-R[None])**2).sum(-1).argmin(1); return float(np.sqrt(((np.bincount(g,minlength=len(R))/len(t)-n)**2).mean()))
def best(R,L,fam,skip=None,n=None):
    out={}
    for k in NAMES:
        T,K=L[k]; keep=np.ones(len(T),bool) if skip is None else fam[K[:,0]]!=skip; S,C,p,J,_=score(T[keep],R); i=int(S.argmin()); t=np.argsort(S)[:300]; Tk=T[keep]; N=min(np.hypot(S[q],200*shared(Tk[q],C[q],p[q],R,n)) for q in t) if n is not None else 0; out[k]=(float(S[i]),np.flatnonzero(keep)[i],float(C[i]),int(p[i]),float(J[i]),float(N))
    return out
Y=np.load(SRC+"/brother.y.npy",mmap_mode="r")
if __name__=="__main__":
    F=draw.fonts(); L=library(); fam=np.array([draw.family(f) for f in F]); print("drawings per set:",{k:len(L[k][0]) for k in L},"typefaces",len(F),flush=True)
    LIM=None if PH=="trial" else float(open("analysis/bar-digits/limit.txt").read().split()[0]); N,seed=(5,100) if PH=="trial" else (10,5000); rows=[]
    for q,kind in enumerate(NAMES+["random"]):
        hit=hit2=hn=0
        for c in range(N):
            rng=np.random.default_rng(seed+100*q+c); tries=0
            while True:
                tries+=1; y,g=make(kind,rng,F,L); z,by=squeeze(y,f"{W}/ctl-{PH}-{os.getpid()}")
                try: d=read(z)
                except Exception as e: print("   not read:",type(e).__name__,g["what"],flush=True); continue
                if len(d["R"])>=(2 if kind=="binary" else 5): break
            A=best(d["R"],L,fam,fam[g["fi"]] if g["fi"]>=0 else None,d["share"]); B=best(d["R"],L,fam,None,d["share"])
            na=min(NAMES,key=lambda k:A[k][0]); nb=min(NAMES,key=lambda k:B[k][0]); 
            if LIM: na=na if A[na][0]<LIM else "random"; nb=nb if B[nb][0]<LIM else "random"
            nn=min(NAMES,key=lambda k:A[k][5]); nn=nn if not LIM or A[nn][0]<LIM else "random"; hn+=nn==kind; hit+=na==kind; hit2+=nb==kind; np.savez(f"{W}/case-{PH}-{kind}-{c}.npz",R=d["R"],n=d["share"],w=d["width"])
            print(f"{kind} {c}: {g['what']} | {by:.0f} bytes a frame, {d['lines']} lines, {len(d['R'])} shapes, draw {tries} | left out:",{k:round(A[k][0],1) for k in NAMES},"->",na,"| with shares:",{k:round(A[k][5],1) for k in NAMES},"->",nn,"| kept in:",{k:round(B[k][0],1) for k in NAMES},"->",nb,flush=True)
        print(f"== {kind}: named rightly with the family left out {hit} of {N}, with shares {hn}, kept in {hit2}",flush=True)
