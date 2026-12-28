"""python3 -I whole.py WORK: whitened (phase-only) cross-correlation of whole soundtracks at 44.1 kHz.
Every pair of the 12 different BELT soundtracks, L and R added up, forwards and backwards; then BELT against the 12 control soundtracks.
Prints the 4 highest places as offset (target start, in source time, samples) and height in standard deviations. Sign - = upside down."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; import glob
w=sys.argv[1]; N=1<<25
pats=['stabilitory-newing-BROTHER/⊕ BROTHER %d-*'%i for i in (0,10,20,30,40,50)]+['one-offs/stabilitory-newing/RATE.webm']+['one-offs/second-channel/'+p for p in ('♐BRING-*.webm','♐CRIMP-*','♐FOLD-*','♐DIAGONAL-*','♐STEM-*')]
def white(x):
    y=np.zeros(N,np.float32); y[:len(x)]=np.diff(x,prepend=x[:1]); F=np.fft.rfft(y); a=np.abs(F); F/=np.maximum(a,1e-3*a.mean()+1e-20); return F
def ft(k,c):
    f=f'{w}/wh_{k}_{c}.npy'
    if not os.path.exists(f):
        x=f32(belt(int(k),w)[:,c]) if not k.startswith('c') else decode(glob.glob(ROOT+'/'+pats[int(k[1:])])[0])[:16337920,c]
        np.save(f,white(x))
    return np.load(f)
def peaks(a,b,d):
    r=np.zeros(N,np.float32)
    for c in (0,1):
        A,B=ft(a,c),ft(b,c); A*=(np.conj(B) if d==1 else B); r+=np.fft.irfft(A,N); del A,B
    s=float(r.std()); out=[]; q=np.abs(r)
    for _ in range(4):
        j=int(q.argmax()); out.append((j if j<N//2 or d==-1 else j-N,float(r[j]/s))); q[max(0,j-300):j+300]=0
    return out
ks=[str(n) for n in DISTINCT]
for i,a in enumerate(ks):
    for b in ks[i+1:]:
        for d in (1,-1): print(a,b,'fwd' if d==1 else 'REV',' '.join(f'{o}:{z:+.0f}' for o,z in peaks(a,b,d)),flush=True)
for c in range(12):
    best=max(((abs(p[1]),a,d,p) for a in ks for d in (1,-1) for p in peaks(a,f'c{c}',d)[:1])); print('CONTROL',pats[c],best,flush=True)
    for q in (0,1): os.remove(f'{w}/wh_c{c}_{q}.npy')
