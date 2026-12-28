"""python3 -I screen.py WORK OUT.npz SOURCES(comma): every 5.9 s chunk of each source soundtrack against every whole
soundtrack, at 11,025 Hz. Both channels against both, forwards and backwards, either sign.
Targets: the 12 different BELT soundtracks, then 12 control soundtracks from other series (first 370 s of each), fixed beforehand.
Score: normalised correlation after a first difference, 1 = identical, -1 = upside down. Top 3 places kept."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; import glob
work,out,src=sys.argv[1],sys.argv[2],[int(a) for a in sys.argv[3].split(',')]
R=11025; C=1<<16; N=1<<22; L=16337920//4
pats=['stabilitory-newing-BROTHER/⊕ BROTHER %d-*'%i for i in (0,10,20,30,40,50)]+['one-offs/stabilitory-newing/RATE.webm']+\
 ['one-offs/second-channel/'+p for p in ('♐BRING-*.webm','♐CRIMP-*','♐FOLD-*','♐DIAGONAL-*','♐STEM-*')]
CTRL=[glob.glob(ROOT+'/'+p)[0] for p in pats]
def low(p,name):
    f=f'{work}/low_{name}.npy'
    if not os.path.exists(f):
        x=decode(p,R)[:L]; x=np.diff(x,axis=0,prepend=x[:1]); np.save(f+'.%d.npy'%os.getpid(),x.astype(np.float32)); os.replace(f+'.%d.npy'%os.getpid(),f)
    return np.load(f)
names=[f'BELT{n}' for n in DISTINCT]+[os.path.basename(p).split('.')[0] for p in CTRL]
X=[low(path(n),f'BELT{n}') for n in DISTINCT]+[low(p,f'ctrl{i}') for i,p in enumerate(CTRL)]
F=[];E=[]
for x in X:
    for c in (0,1):
        y=np.zeros(N,np.float32); y[:len(x)]=x[:,c]; F.append(np.fft.rfft(y))
        cs=np.concatenate([[0],np.cumsum(y.astype(np.float64)**2)]); E.append(np.sqrt(np.maximum(cs[C:]-cs[:-C],0)).astype(np.float32))
rows=[]
for s in src:
    x=X[DISTINCT.index(s)]
    for c in (0,1):
        for a in range(0,L-C+1,C):
            q=x[a:a+C,c]; e=float(np.sqrt((q.astype(np.float64)**2).sum()))
            if e/np.sqrt(C)<3e-5: continue       # digital silence
            for d in (1,-1):
                y=np.zeros(N,np.float32); y[:C]=q[::d]; G=np.conj(np.fft.rfft(y))
                for t in range(len(X)):
                    for tc in (0,1):
                        k=2*t+tc; m=len(E[k]); den=e*np.maximum(E[k],1e-2*e)
                        r=np.fft.irfft(F[k]*G,N)[:m].astype(np.float32)/den
                        ab=np.abs(r)
                        for _ in range(3):
                            j=int(ab.argmax()); rows.append((s,c,a,d,t,tc,j,r[j])); ab[max(0,j-200):j+200]=0
    print(s,flush=True)
np.savez(out,rows=np.array(rows,np.float64),names=names)
