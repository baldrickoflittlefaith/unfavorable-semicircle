# absolute-residual match (known gain) of UE FString names; shuffled controls. usage: urss.py noise.pkl names.txt [frame: u32len|z]
import sys,numpy as np,pickle,struct
exec(open(__file__.replace('urss','dump')).read().split("if __name__")[0])
d=pickle.load(open(sys.argv[1],'rb'));names=sorted(set(l for l in open(sys.argv[2]).read().split() if len(l)>=8));fr=sys.argv[3] if len(sys.argv)>3 else 'u32'
h=np.array([-.05,.09,-.155,.2,.84,.2,-.155,.09,-.05]);h/=h.sum();cv=lambda t:np.convolve(np.pad(t,4,'edge'),h)[8:8+len(t)]
rng=np.random.default_rng(1)
for m,o in d.items():
    if 15 not in o['seasons']or m[:4] in('f47c','5e10','6c5c','0d41','c9b0'):continue
    a=o['a'][1590:].astype('f8');ch=1 if (a.shape[1]==1 or np.abs(a[:,0]-a[:,1]).max()<1e-4) else 2
    s=a[:,0] if ch==1 else a.reshape(-1);s=s[:np.nonzero(abs(s)>.02)[0][-1]+30][:300000]
    N=1<<int(np.ceil(np.log2(len(s)+64)));X=np.fft.rfft(s,N);c2=np.r_[0,np.cumsum(s*s)]
    for e in('u8','alaw','ulaw') if ch==1 else('u8',):
        O=([],[])
        for n in names:
            for q in(0,1):
                w=n if not q else ''.join(rng.permutation(list(n)))
                b=(struct.pack('<I',len(w)+1) if fr=='u32' else b'')+w.encode()+(b'\0' if fr!='raw' else b'')
                t=ENC[e][np.frombuffer(b,'u1')]
                if ch==1:t=cv(t)
                else:
                    t=t.copy()
                    for c in(0,1):t[c::2]=cv(t[c::2])
                n_=len(t);t=t[1:-1];n_-=2   # drop ends
                c=np.fft.irfft(X*np.conj(np.fft.rfft(t,N)),N)[:len(s)-n_+1]
                r=np.sqrt(np.maximum(c2[n_:]-c2[:-n_]-2*c+(t*t).sum(),0)/n_);i=int(r.argmin())
                O[q].append((round(float(r[i]),4),i-1,w))
        R,C=sorted(O[0]),sorted(O[1])
        print(m[:8],e,R[:14],'| ctrl',C[:3],flush=True)
