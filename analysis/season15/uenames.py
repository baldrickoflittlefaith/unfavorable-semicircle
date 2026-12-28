# matched-filter search for UE FString names (u32 len, text, NUL) in every clip, with letter-shuffled controls (same letters/lengths)
# usage: uenames.py noise.pkl names.txt
import sys,numpy as np,pickle
exec(open(__file__.replace('uenames','dump')).read().split("if __name__")[0])
d=pickle.load(open(sys.argv[1],'rb'));names=sorted(set(open(sys.argv[2]).read().split()))
names=[n for n in names if len(n)>=8]
h=np.array([-.04,.09,-.16,.21,.84,.21,-.16,.09,-.04]);rng=np.random.default_rng(1)
cv=lambda t:np.convolve(t,h)[4:4+len(t)]
ENC['s16']=None
def filt(t,ch):
    if ch==1:return cv(t)
    o=t.copy()
    for c in(0,1):o[c::2]=cv(t[c::2])
    return o
def ncc(X,cs,c2,N,n,t):
    t=t-t.mean();tn=np.sqrt((t*t).sum())
    c=np.fft.irfft(X*np.conj(np.fft.rfft(t,N)),N)[:cs.size-n]
    v=(c2[n:]-c2[:-n])-(cs[n:]-cs[:-n])**2/n
    return c/(np.sqrt(np.maximum(v,1e-2))*tn)
def enc(b,e):
    b=np.frombuffer(b,'u1')
    if e=='s16':
        b=b[:len(b)//2*2].reshape(-1,2);v=b[:,0]+256*b[:,1].astype(int);return ((v+32768)%65536-32768)/32768
    return ENC[e][b]
import struct
for m,o in d.items():
    if 15 not in o['seasons']:continue
    a=o['a'][1590:].astype('f8');ch=1 if (a.shape[1]==1 or np.abs(a[:,0]-a[:,1]).max()<1e-4) else 2
    s=a[:,0] if ch==1 else a.reshape(-1);s=s[:np.nonzero(abs(s)>.02)[0][-1]+30][:300000]
    N=1<<int(np.ceil(np.log2(len(s)+64)));X=np.fft.rfft(s,N);cs=np.r_[0,np.cumsum(s)];c2=np.r_[0,np.cumsum(s*s)]
    for e in('u8','alaw','ulaw','s16') if ch==1 else('u8','s16'):
        R=[];C=[]
        for n in names:
            for q in(0,1):
                w=n if not q else ''.join(rng.permutation(list(n)))
                b=struct.pack('<I',len(w)+1)+w.encode()+b'\0'
                best=(-1,0)
                for ph in((0,1) if e=='s16' else (0,)):
                    t=filt(enc(b[ph:],e),ch)
                    if len(t)<8:continue
                    r=ncc(X,cs,c2,N,len(t),t);i=int(r.argmax())
                    z=np.arctanh(min(r[i],.9999))*np.sqrt(len(t)-3)
                    if z>best[0]:best=(z,i,round(float(r[i]),3))
                (C if q else R).append((best,w))
        R.sort(reverse=True);C.sort(reverse=True)
        print(m[:8],e,'real top',[(round(float(b[0]),1),b[2],b[1],w) for b,w in R[:6]],'| ctrl top',[(round(float(b[0]),1),w) for b,w in C[:2]],flush=True)
