"""Question 1: does any pair share scattered pixels? Marks in CHECKS.txt.   python3 -I analysis/speckle/pairs.py PICS.npz LIB.so OUT.tsv
Build the library first: gcc -O3 -shared -fPIC -o LIB.so analysis/speckle/hits.c"""
import numpy as np, sys, ctypes
Z=np.load(sys.argv[1]); lib=ctypes.CDLL(sys.argv[2]); out=open(sys.argv[3],"w"); I=np.int32
skip={"LOCK-video","GOLDEN-2022"}; names=[k for k in Z.files if k not in skip]; P={k:np.ascontiguousarray(Z[k].astype(np.int16)) for k in names}
SAME=[{"LOCK","RELOCK"},{"HARVEST","DEPTH"},{"BRILL","BRILL-49999","BRINE"}]
def odd(a):
    f=a.reshape(-1,3).astype(int); ok=f[:,0]>=0; l=np.roll(f,1,0); r=np.roll(f,-1,0)
    o=ok&np.roll(ok,1)&np.roll(ok,-1)&(np.abs(f-l).max(1)>40)&(np.abs(f-r).max(1)>40)&(np.ptp(f,axis=1)>40); o[[0,-1]]=False; return o.reshape(a.shape[:2])
def grain(a):
    f=a.reshape(-1,3).astype(np.float32); ok=(f[:,0]>=0); ok=ok&np.roll(ok,1)&np.roll(ok,-1); ok[[0,-1]]=False; y=f@np.array([.299,.587,.114],np.float32)
    return np.where(ok,np.clip(y-(np.roll(y,1)+np.roll(y,-1))/2,-60,60),0).astype(np.float32).reshape(a.shape[:2])
ODD={k:odd(P[k]) for k in names}; GR={k:grain(P[k]) for k in names}; print("odd pixels:",{k:int(ODD[k].sum()) for k in names if k[0]!="~"},flush=True)
def cut(way,X,Y):
    (hx,wx),(hy,wy)=X.shape[:2],Y.shape[:2]; f=lambda a:a.reshape(-1,*a.shape[2:])
    if way=="B": h,w=min(hx,hy),min(wx,wy); return f(X[:h,:w]),f(Y[:h,:w])
    X,Y=f(X),f(Y); L=min(len(X),len(Y)); return (X[:L],Y[:L]) if way=="A" else (X[len(X)-L:],Y[len(Y)-L:])
def slides(L,n,rng): m=min(2000,L//20); return rng.integers(m,L-m,n).astype(I)
ptr=lambda a:a.ctypes.data_as(ctypes.c_void_p)
def H(way,x,y,sl):
    X,Y=cut(way,P[x],P[y]); o,_=cut(way,ODD[x],P[y][...,0]); rows=cut(way,np.broadcast_to(np.arange(P[x].shape[0],dtype=I)[:,None],P[x].shape[:2]),P[y][...,0])[0]
    i=np.flatnonzero(o).astype(I); g=np.ascontiguousarray(X[i]); r=rows[i].astype(I); b=((g[:,0]//16)*256+(g[:,1]//16)*16+g[:,2]//16).astype(I); Y=np.ascontiguousarray(Y); res=np.zeros((len(sl),3),I)
    lib.run(len(i),ptr(i),ptr(r),ptr(b),ptr(g),len(Y),ptr(Y),len(sl),ptr(sl),ptr(res),ptr(np.zeros(rows.max()+2,I)),ptr(np.zeros(4096,I))); return len(i),res
def G(way,x,y):
    a,b=cut(way,GR[x],GR[y]); n=np.sqrt((a.astype(float)**2).sum()*(b.astype(float)**2).sum())
    return None if n==0 else np.fft.irfft(np.fft.rfft(a)*np.conj(np.fft.rfft(b)),len(a))/n
ways=lambda x,y:[w for w in "ABC" if w=="A" or (w=="B" and P[y].shape[0]>1 and P[x].shape[1]!=P[y].shape[1]) or (w=="C" and P[x].shape[0]*P[x].shape[1]!=P[y].shape[0]*P[y].shape[1])]
rng=np.random.default_rng(23); T=[]; print("tested\tmeasure\tway\tX\tY\todd\thits\trows\tcolours\tscore\tslides_mean\tslides_max\tslides_as_good",file=out)
ex=[k for k in names if k[0]!="~"]
for x in ex:
    for y in names:
        if x==y: continue
        for w in ways(x,y):
            L=len(cut(w,P[x],P[y])[0]); sl=np.r_[np.zeros(1,I),slides(L,1000,rng)].astype(I)
            if ODD[x].sum()>=100:
                n,s=H(w,x,y,sl); sc=np.minimum(s[:,1],s[:,2]); T.append(("H",w,x,y,int(sc[0]),int((sc[1:]>=sc[0]).sum()) if sc[0] else 1000)); print("yes","H",w,x,y,n,*s[0],sc[0],round(sc[1:].mean(),2),sc[1:].max(),T[-1][5],sep="\t",file=out)
            if y[0]=="~" or x<y:
                c=G(w,x,y)
                if c is None: continue
                q=c[sl]; T.append(("G",w,x,y,float(q[0]),int((q[1:]>=q[0]).sum()))); print("yes","G",w,x,y,"","","","",round(float(q[0]),5),round(float(q[1:].mean()),5),round(float(q[1:].max()),5),T[-1][5],sep="\t",file=out)
    print("done",x,len(T),flush=True)
lim=.05/len(T); print("tests",len(T),"chance allowed",lim)
for m,w,x,y,s,k in sorted([t for t in T if t[5]==0],key=lambda t:(t[0],-t[4])):
    L=len(cut(w,P[x],P[y])[0]); mm=min(2000,L//20); every=np.arange(mm,L-mm).astype(I); sl=every if len(every)<=100000 else slides(L,100000,rng)
    kn="known copy" if any({x,y}<=q for q in SAME) else ""
    if m=="H":
        n,r=H(w,x,y,sl); v=np.minimum(r[:,1],r[:,2]); st=H(w,x,y,np.array([0,1,L-1],I))[1]; one=np.minimum(st[:,1],st[:,2]); small=s<10
    else: c=G(w,x,y); v=c[sl]; one=c[[0,1,L-1]].round(4); small=s<.02
    p=((v>=s).sum()+1)/(len(v)+1); print(m,w,x,y,"score",round(s,4),"| second round: best of",len(v),"slides",round(float(v.max()),4),"as good",int((v>=s).sum()),"chance %.2g"%p,"| in place, one right, one left",one.tolist(),"|","under the size mark" if small else "PASS" if p<=lim else "undecided (too few slides)" if (v>=s).sum()==0 else "no",kn,flush=True)
