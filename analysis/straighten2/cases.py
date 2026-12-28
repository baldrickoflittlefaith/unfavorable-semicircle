"""Known cases with known truth. Run from the project folder. S2_TMP: scratch folder. Everything is seeded."""
import sys,os,csv,numpy as np
from PIL import Image
T2=os.environ['S2_TMP']; os.environ.setdefault('ST_TMP',T2+'/st'); os.environ.setdefault('TIMES_TMP',T2+'/st'); os.makedirs(T2+'/st',exist_ok=True)
sys.path.insert(0,'analysis/straighten')
DOC='sources/community-wiki/docs/'
DESIGN={'sphere':DOC+'Hand_With_Reflecting_Sphere.jpg','brill':DOC+'june_22_brill_composite.jpg','page':DOC+'Wikipedia_art_screencap.jpg','table':DOC+'Under1.jpg','bering':'findings/bering.png'}
def brill():
    """rows of BRILL: number, file time, colour; and the order by file time"""
    z=np.load('analysis/layout/tab.npz'); b=np.flatnonzero(z['season']==99); tm={int(r['number']):int(r['time_utc_epoch']) for r in csv.DictReader(open('analysis/videos.csv',encoding='utf-8')) if r['series']=='brill'}
    num=z['num'][b].astype(int); t=np.array([tm[v] for v in num]); o=np.lexsort((num,t)); return num[o],z['rgb'][b][o].astype(np.float32)
_B=None
def displaced(n,rng):
    """a real stretch of BRILL's order: place k is taken by video out[k]"""
    global _B
    if _B is None: _B=np.argsort(np.argsort(brill()[0]))
    a=rng.integers(0,len(_B)-n); return np.argsort(np.argsort(_B[a:a+n]))
def field(n,rng,L=250,s2=np.log(2)):
    """slowly varying factor of the loss rate, variation as in BRILL (window 250 to 1,000: variance twice chance)"""
    k=int(n/L)+3; g=rng.normal(0,np.sqrt(s2),k); return np.exp(np.interp(np.arange(n)/L+rng.random(),np.arange(k),g))
def lose(N,n,rng):
    """which of N places are held: exactly n, lost in BRILL's pattern (clusters by field, 4% of losses are followed by another)"""
    w=field(N,rng); held=np.ones(N,bool); p=w/w.sum(); o=rng.choice(N,N,replace=False,p=p); k=N-n; j=0
    while held.sum()>n:
        a=o[j]; j+=1; held[a]=0
        if held.sum()>n and rng.random()<.036 and a+1<N: held[a+1]=0
    return held
def degrade(x0,W,n,rng,order='brill',held=None):
    """x0: complete picture as a line. returns colours in the order found, true places"""
    N=len(x0); held=lose(N,n,rng) if held is None else held; tr=np.flatnonzero(held); m=len(tr)
    if order=='brill': o=displaced(m,rng)
    elif order=='none': o=np.arange(m)
    else:
        import st; d,beat=st.clocks(order); s=np.arange(m)*beat; pick=lambda v:np.where(rng.random(m)<(v>0).mean(),rng.choice(v[v>0],m),0)
        o=np.argsort(np.minimum(s+pick(d),s+pick(-d))+rng.normal(0,1,m),kind='stable')
    return x0[tr[o]],tr[o]
def shrink(im,W,h): return np.asarray(im.convert('RGB').resize((W,h),Image.BOX),np.float32).reshape(-1,3)
def picture(im,W,n,loss,rng,order='brill'):
    N=int(round(n/(1-loss))); h=int(np.ceil(N/W)); a=rng.integers(0,W); x0=shrink(im,W,h+1)[a:a+N]     # begins at an unknown column
    return degrade(x0,W,n,rng,order)
def stretch(k,loss,rng):
    """real BRILL: columns k*100 to k*100+99 of all 29 rows, real order and real losses, further losses in the same pattern"""
    num,x=brill(); c=num%1000; s=(c//100==k)&(num<29000); q=(num[s]//1000)*100+c[s]%100; x=x[s]; N=2900; want=int(round(N*(1-loss))); lost=N-len(q)
    h=np.ones(N,bool); extra=len(q)-want
    if extra>0: h=lose(N,N-extra,rng); 
    keep=h[q]; return x[keep],q[keep]
def pd12m(which):
    """the public-domain pictures: 'train','design','test' by a fixed seed"""
    f=sorted(os.listdir(T2+'/pics')); r=np.random.default_rng(7).permutation(len(f)); d={'test':r[:24],'design':r[24:36],'train':r[36:]}[which]; return [T2+'/pics/'+f[i] for i in d]
def load(p): im=Image.open(p); im.draft('RGB',(1024,1024)); return im.convert('RGB')
def sets(which,losses=(.1,.2,.35),n=4000,order='brill',W=100):
    """yields name, loss, colours, true places"""
    for li,l in enumerate(losses):
        if which=='design': L=[(k,Image.open(v)) for k,v in DESIGN.items()]+[('d%02d'%i,load(p)) for i,p in enumerate(pd12m('design'))]
        elif which=='test': L=[('t%02d'%i,load(p)) for i,p in enumerate(pd12m('test'))]
        else: L=[('B%d'%k,k) for k in range(10)]
        for j,(nm,im) in enumerate(L):
            rng=np.random.default_rng([{'design':1,'test':2,'brill':3}[which],li,j]); x,t=stretch(im,l,rng) if which=='brill' else picture(im,W,n,l,rng,order); yield nm,l,np.ascontiguousarray(x,np.float32),t
def score(p,t,W,Wt=None):
    """pairs within 0, 1, 3; recall within 1; places lost against truth; slant"""
    Wt=Wt or W; p=np.asarray(p,int); p=p-p.min(); at=np.full(p.max()+1,-1); at[p]=np.arange(len(p)); i=np.flatnonzero(p>=W); a=at[p[i]-W]; k=a>=0; d=t[i[k]]-t[a[k]]-Wt
    at=np.full(t.max()+1,-1); at[t]=np.arange(len(t)); i=np.flatnonzero(t>=Wt); a=at[t[i]-Wt]; k=a>=0; e=p[i[k]]-p[a[k]]-W
    return [float((abs(d)<=v).mean()) for v in (0,1,3)]+[float((abs(e)<=1).mean()),int(p.max()+1-len(p)),int(t.max()-t.min()+1-len(t))]
def score2(p,t,W):
    """pairs within 1 for any order of the places"""
    p=np.asarray(p,int)-np.min(p); at=np.full(p.max()+1,-1); at[p]=np.arange(len(p)); i=np.flatnonzero(p>=W); a=at[p[i]-W]; k=a>=0; return float((abs(t[i[k]]-t[a[k]]-W)<=1).mean())
