"""E1 in CHECKS.txt. limit_extra.py WORK"""
import sys,os,shutil; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from make import *; import marks,real
from marks import *
def strong(x,h=2048):
    """The R mark at step h, using only pitches within 40 dB of the strongest (30 Hz up)."""
    H=h//32; n=2*h; w=np.hanning(n); st=np.arange(0,len(x)-n,H); M=np.concatenate([np.abs(rfft(frames(x,s,n)*w,axis=1))[:,3:1500] for s in np.array_split(st,max(1,len(st)//500))]); p=np.log10((M**2).mean(0)); k=p>p.max()-4; M=np.log(M[:,k]+1e-5); M-=np.apply_along_axis(lambda v:np.convolve(v,np.ones(9)/9,'same'),1,M) if k.sum()>20 else M.mean(1)[:,None]
    g=h//2//H; a,b=M[:-g],M[g:]; v=1-(a*b).sum(1)/np.sqrt((a*a).sum(1)*(b*b).sum(1)+1e-9); v=np.clip((v-np.median(v))/(1.48*np.median(np.abs(v-np.median(v)))+1e-9),-4,4)*np.hanning(len(v)); o=[]
    N=8*len(v); P=np.abs(rfft(v,N))**2; f0=N/32; w2=N/len(v); near=lambda c:P[int(c-w2):int(c+w2)+1].max(); side=np.array([near(f0+j*2.5*w2) for j in list(range(-10,-1))+list(range(2,11))]); return near(f0)/side.mean(),near(f0)/side.max(),int(k.sum())
W=sys.argv[1]; T=W+'/tmpx'; os.makedirs(T,exist_ok=True); rng=np.random.default_rng(3); S=('greensleeves','alsavoice','fdr'); jobs=[]
for g,how,n in (('A','paul',10),('B','paul',10),('C','none',5),('C','fine',5),('C','rubber2',5),('C','rubber3',5)):
    for i in range(n): jobs.append((g,S[i%3],how,float(np.round(np.exp(rng.uniform(np.log(1.5),np.log(20))),2)),int(rng.choice([2048,4096])) if g=='A' else 2048,('aac','vorbis')[i//3%2],float(rng.uniform(0,.5)),int(rng.integers(1<<30))))
for g,src,how,s,half,c,at,seed in jobs:                       # the same sounds as known2.py
    if g=='A': continue
    s=1. if how=='none' else s; x=np.load(f'{W}/{src}.npy'); L=min(int(15*SR/s+4*half+SR),len(x)); a=int(at*(len(x)-L)); y=codec(stretch(x[a:a+L],how,s,T,np.random.default_rng(seed),half)[:15*SR],c,T).astype(float); print(g,how,src,s,'%.1f, against the highest neighbour %.2f, pitches %d'%strong(y),flush=True)
for n,f,a,d,sd in real.J:
    if n.startswith('LIMIT'): print(n,'%.1f s'%d,'%.1f, against the highest neighbour %.2f, pitches %d'%strong(real.read(f,a,d,sd)),flush=True)
shutil.rmtree(T)
