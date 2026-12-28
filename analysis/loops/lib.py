"""Shared. torch with a graphics card (under 3 GB), or without one: DEV=cpu."""
import os,sys,time,numpy as np,torch
W=os.environ["LOOPS"]+"/"; G=torch.device(os.environ.get("DEV","cuda")); torch.set_num_threads(1)
if G.type=="cuda": torch.cuda.set_per_process_memory_fraction(.17); torch.backends.cuda.cufft_plan_cache[0].max_size=6
# range: lowest and highest pitch, points a second = 8000/DEC, piece in points, evening over pitch +-Hz, over time s, block of the 8,000/s copy
BAND={"A":(40,950,4,16384,5.,.5,1<<20),"B":(950,3800,1,65536,5.,.5,1<<20),"C":(3,60,64,5120,.5,4.,1<<22)}
def meta(f="list.tsv"):
    c={l.split("\t")[0]:l.split("\t") for l in open(W+"ch.tsv")}; o=[]
    for l in open(W+f):
        r=l.rstrip("\n").split("\t")
        if r[0] in c: o.append((r[0],float(c[r[0]][1]),int(c[r[0]][2]),float(c[r[0]][3]),r[4]))
    return o
def channels(k,ch,d):
    """name, sound (half precision), one after the other"""
    x=np.memmap(W+"w/%s.f16"%k,"f2","r") if os.path.getsize(W+"w/%s.f16"%k) else np.zeros(0,"f2")
    if ch==1: yield "M",x; return
    if d<=.002: yield "M",x[::2].copy(); return
    yield "L",x[::2].copy(); yield "R",x[1::2].copy(); yield "D",(x[::2]-x[1::2])
def rmean(a,h):
    c=torch.nn.functional.pad(a.double().cumsum(0),(1,0)); i=torch.arange(len(a),device=G); lo=(i-h).clamp(min=0); hi=(i+h+1).clamp(max=len(a)); return ((c[hi]-c[lo])/(hi-lo)).float()
def even(x,band,sign=False,scale=1.):
    """evened copy of a sound at 8,000 points a second; scale: the sound is treated as if it had 8000*scale points a second"""
    lo,hi,dec,P,hf,ht,N=BAND[band]; sr=8000; m=N//8; step=N-2*m; n=len(x); out=np.zeros(n//dec+1,"f2" if n//dec>1e8 else "f4"); w=dec
    for a in range(0,max(n,1),step):
        s=max(0,a-m); y=torch.tensor(np.asarray(x[s:a+step+m],"f4"),device=G); M=N if len(y)>N//2 or a else N
        if y.abs().max()<1e-5: continue
        y=y-y.mean()
        if sign: y=torch.sign(y)*(y.abs()>1e-5)
        X=torch.fft.rfft(y,M); f0=sr/M; h=max(2,int(hf/f0)); b0,b1=int(lo/f0),int(hi/f0); Y=torch.zeros(M//dec//2+1,dtype=torch.complex64,device=G); Z=X[:b1+h+1]; raw=torch.zeros_like(Y); raw[b0:b1]=X[b0:b1]
        r=torch.fft.irfft(raw,M//dec)/dec; g=torch.sqrt(rmean(r*r,int(ht/2*sr/dec)))>1e-5
        q=torch.sqrt(rmean(Z.abs()**2,h))+1e-20; Z=Z/q; Z=Z*(4/Z.abs().clamp(min=1e-9)).clamp(max=1); Y[b0:b1]=Z[b0:b1]; z=torch.fft.irfft(Y,M//dec); u=g[:len(y)//dec+1]
        if not u.any(): continue
        v=z[:len(y)//dec]; e=torch.sqrt(rmean(v*v,int(ht/2*sr/dec))); v=v/(e+.1*v.std()+1e-20)*g[:len(v)]; p=(a-s)//dec; t=v[p:p+step//dec].cpu().numpy(); out[a//dec:a//dec+len(t)]=t
    return out[:n//dec]
def pieces(x,P,hop):
    st=np.arange(0,max(1,len(x)-P+1),hop) if len(x)>=P else np.zeros(0,int); k=np.array([float(np.square(x[s:s+P],dtype="f4").sum())>.25*P for s in st],bool) if len(st) else np.zeros(0,bool); return st[k]
def match(T,x,P,start,ok,fn,back=False,nb=48):
    """pieces T (n x P points, on the card) against x, blocks of P points; fn(i, j, r) gets likeness r (pairs x P) for piece numbers i and block numbers j. ok(i,j) says which pairs are wanted."""
    T=T.float(); F=torch.fft.rfft((T.flip(1) if back else T)/T.norm(dim=1,keepdim=True),2*P).conj(); c=start
    nblk=(len(x)+P-1)//P
    for b0 in range(0,nblk,256):
        bl=np.arange(b0,min(nblk,b0+256)); I,J=np.meshgrid(np.arange(len(T)),bl,indexing="ij"); I=I.ravel(); J=J.ravel(); k=ok(I,J); I,J=I[k],J[k]
        if not len(I): continue
        seg=np.zeros((len(bl)+1)*P,"f4"); q=x[b0*P:(b0+len(bl)+1)*P]; seg[:len(q)]=q; s=torch.tensor(seg,device=G).unfold(0,2*P,P); X=torch.fft.rfft(s,2*P)
        E=torch.nn.functional.pad(torch.tensor(seg,device=G).double().pow(2).cumsum(0),(1,0)); nrm=(E[P:]-E[:-P])[:len(bl)*P].reshape(len(bl),P).clamp(min=.25*P).sqrt().float()
        for a in range(0,len(I),nb): i=torch.tensor(I[a:a+nb],device=G); j=torch.tensor(J[a:a+nb]-b0,device=G); r=torch.fft.irfft(X[j]*F[i],2*P)[:,:P]/nrm[j]; fn(I[a:a+nb],J[a:a+nb],r)
