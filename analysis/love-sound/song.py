# Check 3 in CHECKS.txt: notes and beat from the times the wave changes sides, with its level thrown away.
# usage: python3 -I song.py NAME.f32 ...      needs numpy, scipy
import sys,os,numpy as np
from scipy import signal as sg
SR=44100
def sides(x,love=False):
    # which of the two levels the wave is on. LOVE's levels are not centred on zero, so it gets its own limits.
    hi,lo=(-.27,-.33) if love else (1e-4,-1e-4)
    s=np.where(x>hi,1,np.where(x<lo,-1,0)); i=np.where(s!=0,np.arange(len(x)),0); np.maximum.accumulate(i,out=i); b=s[i].astype(float)
    if love:                                                    # lost pieces: no side
        q=np.abs(x)<2e-3; e=np.flatnonzero(np.diff(np.r_[0,q.astype(int),0]))
        for a,c in zip(e[::2],e[1::2]):
            if c-a>=200: b[a:c]=0
    return b
def notes(b):
    y=sg.resample_poly(b,1,8); sr=SR/8; n=1024; f,t,Z=sg.stft(y,sr,nperseg=n,noverlap=n-64,nfft=4*n); P=np.abs(Z); m=(f>=100)&(f<=1200)
    F=f[m]; Q=P[m]; k=np.clip(Q.argmax(0),1,len(F)-2); r=np.arange(len(t)); a,c,d=(np.log(Q[k+j,r]+1e-9) for j in(-1,0,1))
    p=F[k]+(f[1])*.5*(a-d)/(a-2*c+d-1e-12); cents=1200*np.log2(np.clip(p,50,None)/440)
    out=[]; i=0
    while i<len(p):                                             # steady: stays within 25 cents of its own middle
        j=i+1
        while j<len(p) and abs(cents[j]-np.median(cents[i:j]))<25: j+=1
        if (j-i)*64/sr>=.09: out.append((t[i],t[j-1],np.median(cents[i:j])))
        i=j
    return out
def conc(c,w): return abs((w*np.exp(2j*np.pi*c/100)).sum())/w.sum()
def beat(b):
    f,t,Z=sg.stft(b,SR,nperseg=2048,noverlap=2048-441); E=np.log(1e-3+np.abs(Z[2:200])); o=np.maximum(np.diff(E,axis=1),0).mean(0); o-=sg.convolve(o,np.ones(100)/100,'same')
    def best(o):
        o=o-o.mean(); a=sg.correlate(o,o,'full',method='fft')[len(o)-1:]; a=a/a[0]; k=25+int(a[25:200].argmax()); return a[k],k/100
    v,k=best(o); g=np.random.default_rng(1); q=o[:len(o)//10*10].reshape(-1,10); nul=[best(g.permutation(q).ravel())[0] for _ in range(200)]
    return v,k,max(nul)
if __name__=='__main__':
    print('sound\tnotes\tshare_of_time\tgrid\tgrid_best_of_200\toffset_cents\tbeat\tbeat_s\tbeat_best_of_200')
    for p in sys.argv[1:]:
        n=os.path.basename(p)[:-4]; x=np.fromfile(p,'f4'); b=sides(x,'LOVE' in n); N=notes(b); g=np.random.default_rng(1)
        c=np.array([q[2] for q in N]); w=np.array([q[1]-q[0] for q in N]); R=conc(c,w); nul=max(conc(c+g.uniform(-50,50,len(c)),w) for _ in range(200))
        ph=np.angle((w*np.exp(2j*np.pi*c/100)).sum())/2/np.pi*100; v,k,u=beat(b)
        print(n,len(c),'%.2f\t%.3f\t%.3f\t%.0f\t%.3f\t%.2f\t%.3f'%(w.sum()/(len(b)/SR),R,nul,ph,v,k,u),sep='\t',flush=True)
