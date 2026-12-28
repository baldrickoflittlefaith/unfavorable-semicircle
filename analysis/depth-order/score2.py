"""Second join score. The clips' coder fades fix every edge to within about 2 samples, and at the tuning joins exactly 2,201 samples (50 ms) are lost.
hum    = log odds that A's end and B's start are one stretch of a steady random signal (spectrum of quiet or loud parts), using the faded blocks too
word   = a word cut in two: does a whole word in a third sound match A's end and B's start at once, 2,201 samples apart
rhythm = are the word and the pause across the cut of a usual length (learnt inside sounds, not at joins)
python3 -I score2.py EDGES.npz FOLD.npz EVENTS.npz tune|test|all [OUT.npz]"""
import sys,numpy as np
from numpy.fft import rfft,irfft
from itertools import product
R=44100;GAP=2201;N=100;m=np.load(sys.argv[1])["med"].astype(float);Z=np.load(sys.argv[2]);S,E=Z["S0"].copy(),Z["E0"].copy();S[35]-=798;E[35]-=798
tune=[(36,45),(51,52),(95,26),(71,48)];held=[(45,51),(52,95),(26,71),(48,6)]
ev=[[tuple(map(float,p.split("-"))) for p in r.split(",")] for r in np.load(sys.argv[3])["ev"]];T=2.25
Y=np.stack([m[j][S[j]-3000:S[j]+99327+3000] for j in range(N)])      # row: 3000 before the start edge to 3000 after the end edge
nf=1<<18;fr=np.fft.rfftfreq(nf,1/R)
def band(lo,hi):
    g=1/(1+(fr/hi)**12)*(1-1/(1+(fr/lo)**8) if lo else 1);return irfft(rfft(Y,nf)*g,nf)[:,:Y.shape[1]]
def rms(j,end):
    v=Y[j][-3000-1024-4410:-3000-1024] if end else Y[j][3000+1024:3000+1024+4410];return v.std()
QA=np.array([rms(j,1)<3000 for j in range(N)]);QB=np.array([rms(j,0)<3000 for j in range(N)])
def acov(X,quiet):
    p=0;k=0;w=np.hanning(13230)
    for x,y in zip(X,Y):
        for a in range(4100,len(x)-4100-13230,3300):
            v=y[a:a+13230].reshape(6,-1).std(1)
            if (v.max()<3500) if quiet else (v.min()>3500):f=x[a:a+13230];p=p+np.abs(rfft(f*w,1<<17))**2/f.var();k+=1
    c=irfft(p/k,1<<17);return c[:60000]/c[0],k
def hum(cut,ln,nug,lo=0,D=16):
    X=band(lo,cut);k=int(ln*R)//D;nb=1024//D;w=np.sin(np.pi/2*((np.arange(nb)+.5)*D)/1024)
    pa=99327+3000-D//2-D*np.arange(k)[::-1];pb=3000+D//2+D*np.arange(k);A=X[:,pa].copy();B=X[:,pb].copy()
    FA=np.eye(k);t=k-nb;FA[t:,t:]=np.diag(w[::-1]**2)+np.fliplr(np.diag(w*w[::-1]));FB=np.eye(k);FB[:nb,:nb]=np.diag(w**2)-np.fliplr(np.diag(w*w[::-1]))
    A/=A[:,:k-nb].std(1)[:,None];B/=B[:,nb:].std(1)[:,None];tot=np.zeros((N,N))
    for quiet in (0,1):
        c,q=acov(X,quiet);d=np.abs(pa[:,None]-pa[None]);I=nug*np.eye(k);K=FA@c[d]@FA.T+I;KB=FB@c[d]@FB.T+I
        C=FA@c[(pb[None]+99327+GAP)-pa[:,None]]@FB.T;L=np.linalg.inv(K);LB=np.linalg.inv(KB);G=C.T@L;V=KB-G@C;Vi=np.linalg.inv(V);P=A@G.T
        r=-.5*(np.einsum("ij,jk,ik->i",P,Vi,P)[:,None]-2*P@Vi@B.T+np.einsum("ij,jk,ik->i",B,Vi-LB,B)[None])-.5*np.linalg.slogdet(V)[1]+.5*np.linalg.slogdet(KB)[1]
        both=QA[:,None]&QB[None];tot=np.where(both if quiet else ~both,r,tot)
    return tot
def word(ln,lo,hi,kind,only=None,D=10,sk=512):      # only: work out just the rows and columns of these pairs
    X=band(lo,hi)[:,3000+sk:3000+99327-sk][:,::D];n=X.shape[1];k=int(ln*R)//D;F=rfft(X,1<<15);c=np.cumsum(np.c_[np.zeros(N),X**2],1);e=c[:,k:]-c[:,:-k];M=e.shape[1]
    sh=k+int(round((GAP+2*sk-D)/D));A=X[:,-k:];B=X[:,:k];na=(A**2).sum(1);nb=(B**2).sum(1)
    ra=[irfft(F*np.conj(rfft(A[i],1<<15)),1<<15)[:,:M].astype(np.float32) for i in range(N)];rb=np.stack([irfft(F*np.conj(rfft(B[i],1<<15)),1<<15)[:,:M].astype(np.float32) for i in range(N)]);out=np.full((N,N),-9.)
    e1,e2=e[:,:M-sh].astype(np.float32),e[:,sh:].astype(np.float32)
    for i in range(N):
        a=ra[i][:,:M-sh];ca=a/np.sqrt(e1*na[i]+1)
        for j in range(N):
            if j==i or (only and i+1 not in [q[0] for q in only] and j+1 not in [q[1] for q in only]):continue
            b=rb[j][:,sh:]
            if kind=="joint":r=(a+b)/np.sqrt((e1+e2)*(na[i]+nb[j])+1)
            else:r=np.minimum(ca,b/np.sqrt(e2*nb[j]+1))
            r[[i,j]]=0;out[i,j]=r.max()
    return out
def rhythm(sl=.14,sq=.16):
    def g(x,mu,s):return -.5*((x-mu)/s)**2
    out=np.zeros((N,N));gp=GAP/R
    for i in range(N):
        a=ev[i][-1];la=a[1]>=T-.03
        for j in range(N):
            b=ev[j][0];lb=b[0]<=.03
            if la and lb:out[i,j]=g(a[1]-a[0]+gp+b[1],.8,sl) if a[0]>0 else -2
            elif not la and not lb:out[i,j]=g(T-a[1]+gp+b[0],.78,sq)
            elif la:out[i,j]=g(a[1]-a[0]+gp/2,.8,sl)+g(b[0]+gp/2,.78,sq)
            else:out[i,j]=g(b[1]+gp/2,.8,sl)+g(T-a[1]+gp/2,.78,sq)
    return np.maximum(out,-8)
def rank(M,pairs):
    r=[]
    for a,b in pairs:
        o=np.arange(N)!=a-1;o2=np.arange(N)!=b-1;v=M[a-1,b-1];r.append((int((M[a-1][o]>v).sum())+1,int((M[:,b-1][o2]>v).sum())+1))
    return r
def show(n,M,p=tune):
    r=rank(M,p);print(n,"| next-rank, previous-rank:",r,"| mean log rank %.2f"%np.mean(np.log([q[0] for q in r])),"| score",[round(float(M[a-1,b-1]),2) for a,b in p],"| best in row",[round(float(np.delete(M[a-1],a-1).max()),2) for a,b in p],flush=True)
if __name__=="__main__":
    if sys.argv[4]=="tune":
        print("quiet ends",QA.sum(),"quiet starts",QB.sum());show("rhythm",rhythm())
        for cut,ln,nug in product((200,400),(.1,.2,.35),(1e-3,1e-2,1e-1)):show(f"hum cut {cut} len {ln} noise {nug}",hum(cut,ln,nug))
        for ln,(lo,hi),k in product((.1,.2,.35),((60,1700),(250,1700)),("joint","min")):show(f"word len {ln} band {lo}-{hi} {k}",word(ln,lo,hi,k,tune))
