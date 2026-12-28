"""Join scores. wave = log odds that A's end and B's start are one stretch of a steady random signal with this recording's own spectrum,
with a gap of about 52 ms lost between them, against being two unrelated stretches. python3 -I score.py ENDS.npz EDGES.npz tune|test [OUT.npz]"""
import sys,numpy as np
from itertools import product
R=44100;D=22;Z=np.load(sys.argv[1]);S,E=Z["S"],Z["E"];m=np.load(sys.argv[2])["med"].astype(float);N=len(S)
tune=[(36,45),(51,52),(95,26),(71,48)];held=[(45,51),(52,95),(26,71),(48,6)]
def fir(cut,n=133):
    t=np.arange(n)-n//2;h=np.sinc(2*cut/R*t)*np.hanning(n+2)[1:-1];return h/h.sum()
def ends(cut,ln,skipA,skipB,scale):
    h=fir(cut);k=int(ln*R)//D;H=len(h)//2;A=[];B=[];full=[]
    for j in range(N):
        v=m[j][S[j]+800:E[j]-1000];f=np.convolve(v,h,"valid");g=f.std() if scale else 1.;full.append(f/f.std())
        a=E[j]-skipA-1-H;b=S[j]+skipB+H;y=np.convolve(m[j],h,"same");y=y-f.mean();A.append(y[a-D*np.arange(k)[::-1]]/g);B.append(y[b+D*np.arange(k)]/g)
    return np.array(A),np.array(B),full,2*H+1
def acov(full):
    n=1<<18;p=0
    for f in full:p=p+np.abs(np.fft.rfft((f-f.mean())*np.hanning(len(f)),n))**2/len(f)
    c=np.fft.irfft(p/N,n);return c[:60000]/c[0]
def wave(cut,ln,skipA,skipB,nug,scale=1,gaps=range(2100,2500,20)):
    A,B,full,H=ends(cut,ln,skipA,skipB,scale);c=acov(full);k=A.shape[1];i=np.arange(k)*D;I=np.eye(k)
    K=c[abs(i[:,None]-i)]+nug*I;L=np.linalg.inv(K);qa=np.einsum("ij,jk,ik->i",A,L,A);qb=np.einsum("ij,jk,ik->i",B,L,B);ld=np.linalg.slogdet(K)[1];out=[]
    for g in gaps:
        dd=g+skipA+skipB+H+1+i[None,:]+i[::-1][:,None];C=c[dd];G=C.T@L;V=K-G@C;Vi=np.linalg.inv(V);P=A@G.T       # B given A
        r=-.5*(np.einsum("ij,jk,ik->i",P,Vi,P)[:,None]-2*P@Vi@B.T+np.einsum("ij,jk,ik->i",B,Vi,B)[None])-.5*np.linalg.slogdet(V)[1]+.5*qb[None]+.5*ld;out.append(r)
    out=np.array(out);t=out.max(0);return t+np.log(np.exp(out-t).mean(0))
def spec(ln,lo=60,hi=8000,nb=24):
    e=np.geomspace(lo,hi,nb+1);n=int(ln*R);f=np.fft.rfftfreq(n,1/R);w=np.hanning(n);q=np.digitize(f,e)
    def b(v):
        p=np.abs(np.fft.rfft(v*w))**2;return np.array([np.log(p[q==i].mean()+1) if (q==i).any() else 0 for i in range(1,nb+1)])
    A=np.array([b(m[j][E[j]-1000-n:E[j]-1000]) for j in range(N)]);B=np.array([b(m[j][S[j]+800:S[j]+800+n]) for j in range(N)])
    mu=(A.mean(0)+B.mean(0))/2;sd=np.sqrt((A.var(0)+B.var(0))/2)+1e-6;A=(A-mu)/sd;B=(B-mu)/sd;la,lb=A.mean(1),B.mean(1)
    s=-((A[:,None]-A.mean(1)[:,None,None]-B[None]+B.mean(1)[None,:,None])**2).mean(2);return s,-np.abs(la[:,None]-lb[None])
def z(M):
    o=~np.eye(N,dtype=bool);return (M-M[o].mean())/M[o].std()
def rank(M,pairs):
    r=[]
    for a,b in pairs:
        o=np.arange(N)!=a-1;row=M[a-1];o2=np.arange(N)!=b-1;r.append((int((row[o]>row[b-1]).sum())+1,int((M[:,b-1][o2]>row[b-1]).sum())+1))
    return r
if __name__=="__main__":
    if sys.argv[3]=="tune":
        for cut,ln,sk,nug in product((200,350,800),(.05,.15,.3),((1000,800),(700,500)),(1e-4,1e-2)):
            M=wave(cut,ln,*sk,nug);r=rank(M,tune);print("wave cut",cut,"len",ln,"skip",sk,"noise",nug,"| next-rank, previous-rank:",r,"| mean log rank %.2f"%np.mean(np.log([q[0] for q in r])),"| scores",[round(float(M[a-1,b-1]),1) for a,b in tune],"| median %.1f"%np.median(M),flush=True)
        for ln in (.1,.25,.5):
            s,l=spec(ln)
            for n,M in (("spectrum",s),("loudness",l),("both",z(s)+z(l))):r=rank(M,tune);print(n,"len",ln,r,"mean log rank %.2f"%np.mean(np.log([q[0] for q in r])))
