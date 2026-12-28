# read name slots: annealed Gibbs over letters, ideal low-pass forward model + trigram identifier model.
# usage: readtext.py noise.pkl prefix enc end slots.json corpus.txt fc(0..1) out.txt [seed]
import sys,json,re,math,numpy as np
exec(open(__file__.replace('readtext','dump')).read().split("if __name__")[0])
pkl,k,enc,end,sl,corp,fc,out=sys.argv[1:9];end=int(end);fc=float(fc);seed=int(sys.argv[9]) if len(sys.argv)>9 else 0
a=get(pkl,k)[1600:].astype('f8');st=not(a.shape[1]==1 or abs(a[:,0]-a[:,1]).max()<1e-4);ch=2 if st else 1
s=(a.reshape(-1) if st else a[:,0])[:end]*128+(128 if enc=='u8' else 0)
CH='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_/.- ';ix={c:i for i,c in enumerate(CH)};n=len(CH);V=np.array([ord(c) for c in CH],float)
tri=np.full((n+1,n+1,n+1),.02);
for w in open(corp).read().split('\n'):
    if not w:continue
    m,w=w.split('\t');m=float(m);q=[n,n]+[ix[c] for c in w if c in ix]+[n]
    for x,y,z in zip(q,q[1:],q[2:]):tri[x,y,z]+=m
bi=tri.sum(0)+.05;bi/=bi.sum(1,keepdims=True);LP=np.log(.85*tri/tri.sum(2,keepdims=True)+.15*bi[None])
SL=json.load(open(sl));L=14
t=np.arange(-L,L+1);h=np.sinc(fc*t)*fc*np.hanning(2*L+3)[1:-1]**.3;h/=h.sum()
x0=np.zeros(end);lab=np.full(end,-1);x0[:]=np.clip(s,0,127)
for p,m in SL:
    x0[p-5:p+m+5]=0;x0[p-4]=m+1
    if p+m+1<end:x0[p+m+1]=0
nx={p for p,_ in SL}
for p,m in SL:
    if p+m+5 not in nx and p+m+1<end:x0[p+m+1]=20
rng=np.random.default_rng(seed);pos=[]
for p,m in SL:
    for i in range(p,p+m):lab[i]=int(abs(V-s[i]).argmin());x0[i]=V[lab[i]];pos.append(i)
start={p:m for p,m in SL};own={}
for p,m in SL:
    for i in range(p,p+m):own[i]=(p,m)
def conv(x):
    y=np.empty_like(x)
    for c in range(ch):y[c::ch]=np.convolve(np.pad(x[c::ch],L,'edge'),h,'valid')
    return y
r=s-conv(x0);sig=8.
def lab2(i,p,m):return n if i<p or i>=p+m else lab[i]
def lmcost(i,p,m,cands):
    a,b,d,e=lab2(i-2,p,m),lab2(i-1,p,m),lab2(i+1,p,m),(lab2(i+2,p,m) if i+1<p+m else None)
    c=LP[a,b,cands]+LP[b,cands,d]
    if e is not None:c=c+LP[cands,d,e]
    return c
al=np.arange(n);pos=np.array(pos);hh=(h*h).sum()
sweeps=70
for sw in range(sweeps):
    T=max(.02,2.5*(1-sw/(sweeps-12)));
    for i in rng.permutation(pos):
        p,m=own[i];lo=i-L*ch;hi=i+L*ch+1;j=np.arange(lo,hi,ch);ok=(j>=0)&(j<end);j=j[ok];hk=h[ok]
        g=(hk*hk).sum();c=(r[j]*hk).sum();d=V-V[lab[i]]
        E=-(g*d*d-2*d*c)/(2*sig*sig)+lmcost(i,p,m,al)
        E=(E-E.max())/T;q=np.exp(E);q/=q.sum();z=int(rng.choice(n,p=q)) if T>.03 else int(E.argmax())
        if z!=lab[i]:r[j]-=d[z]*hk;lab[i]=z;x0[i]=V[z]
        # neighbour swap move (near-Nyquist ambiguity)
        if i+ch<p+m and rng.random()<.5:
            i2=i+ch;A,B=lab[i],lab[i2]
            if A!=B:
                dv=V[B]-V[A];rn=r.copy() if False else None
                j1=np.arange(max(0,0),0)
                jj=np.arange(lo,hi+ch,ch);w=np.zeros(len(jj));w[:2*L+1]+=dv*h;w[1:]-=dv*h;o2=(jj>=0)&(jj<end)
                dE=-((r[jj[o2]]-w[o2])**2-r[jj[o2]]**2).sum()/(2*sig*sig)
                def full():
                    q=[lab2(u,p,m) for u in range(p-2,p+m+1)];return sum(LP[x,y,z] for x,y,z in zip(q,q[1:],q[2:]))
                f0=full();lab[i],lab[i2]=B,A;dE+=full()-f0
                if np.log(rng.random()+1e-300)<dE/T:r[jj[o2]]-=w[o2];x0[i],x0[i2]=V[B],V[A]
                else:lab[i],lab[i2]=A,B
    sig=max(1.,.7*sig+.3*r[pos].std())
print('resid rms',r[pos].std().round(2),'sig',round(sig,2))
with open(out,'w') as f:
    for p,m in SL:
        f.write('%5d %2d %5.1f %s\n'%(p,m,r[p:p+m].std(),''.join(CH[lab[i]] for i in range(p,p+m))))
