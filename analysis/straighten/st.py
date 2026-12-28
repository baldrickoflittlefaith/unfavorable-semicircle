"""Shared code: loading, controls, evidence with fitted settings. Run from the project folder. Set ST_TMP to a scratch folder."""
import numpy as np,ctypes,os,subprocess,csv,datetime as DT
H='analysis/straighten'; TMP=os.environ['ST_TMP']; so=TMP+'/st.so'
if not os.path.exists(so) or os.path.getmtime(so)<os.path.getmtime(H+'/align.c'): subprocess.check_call(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC','-o',so,H+'/align.c','-lm'])
C=ctypes.CDLL(so); P=ctypes.c_void_p; f=ctypes.c_float; I=ctypes.c_int
from concurrent.futures import ThreadPoolExecutor
THREADS=4
def many(f_,args): 
    """up to four layouts at once, inside one process"""
    with ThreadPoolExecutor(THREADS) as ex: return list(ex.map(lambda a:f_(*a),args))
C.forward.restype=ctypes.c_double; C.forward.argtypes=[I,P,P,P,I,I,I,I,I,P,P,P,f,ctypes.c_double,P,P,P,P]; C.density.argtypes=[I,P,P,P]
NS=4; NO=6; NB=8; NC0=3+2*NO; NC=NC0+NB; LO=(0,1,2,3,5,9)
def density(x):
    x=np.ascontiguousarray(x,np.float32); o=np.empty(len(x),np.float32); w=np.array([0,.1,.3,.6],np.float32); C.density(len(x),x.ctypes.data,w.ctypes.data,o.ctypes.data); return o
MODEL=os.environ.get('ST_MODEL','deepnarrow')
def mask(w,m0):
    """which forecasts a model may use; m0: index of the first blend"""
    if MODEL in ('narrow','straight','deepnarrow'): w[4:m0]=0
    if MODEL=='straight': w[m0+1:]=0
    if not MODEL.startswith('deep'): w[m0+4:]=0
    return w
class Fit: pass
def start(D):
    w=np.zeros((NC,NS)); w[0,0]=.15; w[1]=.08; w[2]=.03
    for r in range(2):
        for o in range(NO):
            if LO[o]<=D: w[3+r*NO+o]=(.05 if r==0 else .02)
    w[NC0:]=.03; w=mask(w,NC0)
    return w/w.sum()
def forward(x,bg,W,w,q,tl,sw,G,KM=12,D=8,rows=1,hid=None,prune=1e-7,force=None):
    n=len(x); x=np.ascontiguousarray(x,np.float32); w=np.ascontiguousarray(w,np.float32); q=np.array(q,np.float32); tl=np.array(tl,np.float32); g=np.zeros(n,np.int32); r=np.zeros((NC,NS)); pre=np.zeros(n,np.float32)
    h=None if hid is None else np.ascontiguousarray(hid,np.uint8)
    fo=None if force is None else np.ascontiguousarray(force,np.int32)
    e=C.forward(n,x.ctypes.data,bg.ctypes.data,None if h is None else h.ctypes.data,W,G if rows else 1,KM if rows else 0,D,rows,w.ctypes.data,q.ctypes.data,tl.ctypes.data,sw,prune,None if force is None else fo.ctypes.data,g.ctypes.data,r.ctypes.data,pre.ctypes.data)
    return e,g,r,pre
def fit(x,W,bg=None,G=None,D=8,rows=1,hid=None,iters=6,w=None,q=(.01,.2),tl=(.1,.4),sw=.003,**k):
    """evidence at width W, settings fitted by a few rounds of expectation and maximisation; the best round is returned"""
    bg=density(x) if bg is None else bg; G=G or int(len(x)*1.0)+50; w=start(D) if w is None else w
    if not rows: w=w.copy(); w[3:]=0; w/=w.sum()
    best=None
    for it in range(iters):
        e,g,r,pre=forward(x,bg,W,w,q,tl,sw,G,D=D,rows=rows,hid=hid,**k)
        if best is None or e>best.e:
            gain=9e9 if best is None else e-best.e; best=Fit(); best.e,best.g,best.w,best.q,best.tl,best.pre,best.it,best.sw=e,g,w,q,tl,pre,it,sw
            if gain<.5: break
        elif e<best.e-2: break
        w=r+1e-3*(w>0); w=w/w.sum()
        if rows:
            s=np.diff(np.r_[0,g]); c=np.convolve(s,np.ones(101)/101,'same'); m=np.median(c); z=[]   # the calmer and the lossier half of the season, by windows of 101 videos
            for u in (s[c<=m],s[c>m]):
                ng=(u>0).sum(); k_=u.sum(); z.append(((ng+.3)/(len(u)+3.),1-(ng+1)/(k_+1.5) if k_ else .1))
            q=tuple(float(np.clip(a[0],5e-4,.6)) for a in z); tl=tuple(float(np.clip(a[1],.05,.8)) for a in z)
    return best
def data():
    db={r['youtube_id']:r for r in csv.DictReader(open('sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv',encoding='utf-8'),delimiter='\t')}
    Pt=lambda s:DT.datetime.strptime(s[:19],'%Y-%m-%d %H:%M:%S').replace(tzinfo=DT.timezone.utc).timestamp()
    return [(int(r['season']),int(r['number']),int(r['time_utc_epoch']),Pt(db[r['youtube_id']]['upload_time_as_listed']),int(r['r']),int(r['g']),int(r['b']),r['youtube_id'])
            for r in csv.DictReader(open('analysis/videos.csv',encoding='utf-8')) if r['series']=='unnamed']
def back(s): return 4 if str(s) in ('15','16','17') else 6
def season(s,order='best'):
    """colours (0 to 255, from analysis/videos.csv), clocks and titles. s: '7a', '7b' or a number"""
    R=[r for r in data() if r[0]==int(str(s).strip('ab'))]; R.sort(key=lambda r:(r[2],r[3]))
    if s=='7a': R=[r for r in R if r[2]<1429300000]
    if s=='7b': R=[r for r in R if r[2]>=1429300000]
    k={'file':lambda r:(r[2],r[3]),'listed':lambda r:(r[3],r[2]),'earlier':lambda r:(min(r[2],r[3]),max(r[2],r[3])),'best':lambda r:(min(r[2],r[3]-back(s)),r[2],r[3])}[order]; R.sort(key=k)
    return np.array([r[4:7] for r in R],np.float32),np.array([r[2:4] for r in R]),[(r[1],r[7]) for r in R]
def brill():
    z=np.load('analysis/layout/tab.npz'); b=np.flatnonzero(z['season']==99); b=b[np.argsort(z['num'][b])]; return z['rgb'][b].astype(np.float32),z['num'][b]
DOC='sources/community-wiki/docs/'; GAL='analysis/pictures-study/gallery/'
CTRL={'sphere':DOC+'Hand_With_Reflecting_Sphere.jpg','brill':DOC+'june_22_brill_composite.jpg','page':DOC+'Wikipedia_art_screencap.jpg','table':DOC+'Under1.jpg','bering':'findings/bering.png',
      'harvest':GAL+'harvest-750x700.png','clean':GAL+'clean-512x512.png','rapid':GAL+'rapid-500.png','lock':GAL+'lock-relock-250x250.png','brother':GAL+'brother-512x512.png'}
def control(nm,W,h):
    """a complete known picture, W x h, by averaging"""
    from PIL import Image
    return np.asarray(Image.open(CTRL[nm]).convert('RGB').resize((W,h),Image.BOX),np.float32).reshape(-1,3)
def upright(g,true,W,tol=(1,3),Wt=None):
    """share of layout pairs (video, the one above it) whose true places are one row apart within tol"""
    Wt=Wt or W; p=np.arange(len(g))+g; at=np.full(p[-1]+1,-1); at[p]=np.arange(len(g)); i=np.flatnonzero(p>=W); a=at[p[i]-W]; k=a>=0; d=true[i[k]]-true[a[k]]-Wt; return [float((abs(d)<=t).mean()) for t in tol]
def shuffle(x,b,rng): c=[np.arange(i,min(i+b,len(x))) for i in range(0,len(x),b)]; return x[np.concatenate([c[i] for i in rng.permutation(len(c))])]
so2=TMP+'/sample.so'
if not os.path.exists(so2) or os.path.getmtime(so2)<os.path.getmtime(H+'/sample.c'): subprocess.check_call(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC','-o',so2,H+'/sample.c','-lm'])
Q=ctypes.CDLL(so2); d_=ctypes.c_double; Q.sample.restype=d_; Q.sample.argtypes=[I,P,P,I,I,P,P,f,f,d_,d_,I,ctypes.c_long,ctypes.c_uint64,P,P,P,P,P]; Q.realign.argtypes=[I,P,P,I,P,P,I,I,P,P]; Q.shares.argtypes=[I,P,P,I,I,P,P,P,P,P,P]
M0=3+NO; MC=M0+NB
def refit(x,bg,W,D,w,seq,run,iters=4,hp=None):
    for _ in range(iters):
        r=np.zeros((MC,NS)); Q.shares(len(x),x.ctypes.data,bg.ctypes.data,W,D,w.ctypes.data,seq.ctypes.data,run.ctypes.data,r.ctypes.data,None,hp); r=r+.5*(w>0); w=np.ascontiguousarray(r/r.sum(),np.float32)
    return w
def rates(run,half=150,mean=None):
    k=np.ones(2*half+1); n=len(run); m=run.mean(); c=np.convolve(np.minimum(run,8),k,'same')+20*m; z=np.convolve(np.ones(n),k,'same')+20; v=c/z; v=v if mean is None else v*(mean/(1-mean))/max(v.mean(),1e-6); return np.ascontiguousarray(np.clip(v/(1+v),.0005,.6),np.float32)
def draw(x,W,g,D=1,rounds=40,moves=300000,keep=15,heat=2.,swap=0.,smax=1,oa=2.,ob=1.,seed=1,bg=None,rate=None,hid=None):
    """start from gaps g (cumulative), settle while cooling from `heat` to 1, then keep the last `keep` layouts. Returns list of (seq, run), log probabilities, weights"""
    x=np.ascontiguousarray(x,np.float32); n=len(x); bg=density(x) if bg is None else bg; seq=np.arange(n,dtype=np.int32); run=np.ascontiguousarray(np.diff(np.r_[0,g]),np.int32); run[0]=0
    w=np.zeros((MC,NS),np.float32); w[0,0]=.1; w[1:3]=.05; w[M0:]=.05
    for o in range(NO):
        if LO[o]<=D: w[3+o]=.05
    h_=None if hid is None else np.ascontiguousarray(hid,np.uint8); hp=None if hid is None else h_.ctypes.data; w=mask(w,M0); w=refit(x,bg,W,D,w/w.sum(),seq,run,4,hp); out=[]; lp=[]; a=np.zeros(8)
    for r in range(rounds):
        t=max(1.,heat-(heat-1)*r/max(1,(rounds-keep)*.7)); rt=rates(run,mean=rate if MODEL!='deepfree' or rate is None else float(np.clip(run.sum()/(n+run.sum()),rate/2,min(.6,rate*1.25)))); lg=np.zeros(1)
        e=Q.sample(n,x.ctypes.data,bg.ctypes.data,W,D,w.ctypes.data,rt.ctypes.data,oa,ob,t,swap,smax,moves,seed*1000+r+1,hp,seq.ctypes.data,run.ctypes.data,a.ctypes.data,lg.ctypes.data)
        assert a[7]<.5,('bookkeeping',a[7]); lp.append((e,lg[0],int(run.sum())))
        if r>=rounds-keep: out.append((seq.copy(),run.copy()))
        else: w=refit(x,bg,W,D,w,seq,run,2,hp)
    return out,np.array(lp),w,a
def place(seq,run):
    """position of each video"""
    p=np.cumsum(run+1)-1; o=np.empty(len(seq),int); o[seq]=p; return o
def pairs_of(pos,W):
    at=np.full(pos.max()+1,-1); at[pos]=np.arange(len(pos)); i=np.flatnonzero(pos>=W); a=at[pos[i]-W]; k=a>=0; return i[k],a[k]
def up(pos,true,W,Wt,tol=(1,3)):
    i,a=pairs_of(pos,W); d=true[i]-true[a]-Wt; return [round(float((abs(d)<=t).mean()),3) for t in tol]
def agree(pos,others,W,tol=1):
    """for each upright pair of the layout: the share of the other layouts that keep it within tol"""
    i,a=pairs_of(pos,W); c=np.zeros(len(i))
    for q in others: c+=abs(q[i]-q[a]-W)<=tol
    return i,a,c/len(others)
def middle(P_,W): v=[np.mean([agree(p,[q],W)[2].mean() for q in P_ if q is not p]) for p in P_]; return P_[int(np.argmax(v))],max(v)

# ---- evidence over widths, loss rates chosen by the evidence
RL=(.0005,.003,.01,.03,.06,.1,.15,.2,.27,.35,.45,.55)
class Ev: pass
def base(x,bg,iters=15,hid=None): return fit(x,50,bg,rows=0,iters=iters,hid=hid).e
def evidence(x,W,bg,D=2,at=(3,6),w=None,G=None,passes=3,hid=None):
    """log2 evidence at width W. Rates (few, many) by steps on the ladder RL, weights by refitting; whatever gives the most"""
    n=len(x); G=G or int(n*1.3)+100; w=start(D) if w is None else w; a=list(at); best=None; c={}
    def go(a,w,key=None):
        q=(RL[a[0]],RL[a[1]]); return forward(x,bg,W,w,q,q,.003,G,D=D,prune=1e-5,hid=hid)
    for it in range(passes):
        e,g,r,_=go(a,w)
        if best is None or e>best.e: best=Ev(); best.e,best.g,best.w,best.a=e,g,w,tuple(a)
        w=r+1e-3*(w>0); w=w/w.sum(); done={tuple(a):(e if it==0 else -9e18)}
        moved=True
        while moved:
            moved=False
            for d in ((1,0),(-1,0),(0,1),(0,-1)):
                b=(a[0]+d[0],a[1]+d[1])
                if b[0]<0 or b[1]>=len(RL) or b[0]>b[1] or b in done: continue
                e,g,r,_=go(b,w); done[b]=e
                if e>best.e: best.e,best.g,best.w,best.a=e,g,w,b; a=list(b); moved=True; break
    best.lost=int(best.g[-1]); best.rate=best.lost/(n+best.lost) if best.lost else .001; return best
def ends(x,W,bg,b=None,D=2,G=None,hid=None):
    """two starts: the reading from the front and the reading from the back"""
    r=scan(x,[W],bg,D=D,b=b,G=G,hid=hid)[W]; h=None if hid is None else hid[::-1]; q=scan(x[::-1].copy(),[W],bg[::-1].copy(),D=D,b=b,G=G,hid=h)[W]; g=q.g[-1]-q.g[::-1]; return r,q,np.ascontiguousarray(g,np.int32)
def scan(x,Ws,bg=None,D=2,fine=0,b=None,**k):
    """evidence in bits above no rows, for each width; then every `fine`-th width around the best"""
    bg=density(x) if bg is None else bg; b=base(x,bg,hid=k.get('hid')) if b is None else b; R={}
    def one(W):
        r=None
        for at in ((1,3),(3,5),(4,9),(3,10),(5,10),(8,10)):      # six starts (the controls had three: (1,3),(4,6),(7,8)), always from the same weights: a start carried over from the last width got stuck
            q=evidence(x,W,bg,D,at,None,passes=1,**k)
            if r is None or q.e>r.e: r=q
        q=evidence(x,W,bg,D,r.a,r.w,passes=3,**k); r=q if q.e>r.e else r
        R[W]=r; r.gain=r.e-b
    many(one,[(W,) for W in Ws])
    if fine:
        s=max(np.diff(Ws)); m=max(R,key=lambda v:R[v].gain)
        many(one,[(W,) for W in range(max(4,m-s+1),m+s) if W not in R and (W-m)%fine==0])
    return R
def clocks(s):
    _,t,_=season(s); d=t[:,0]-(t[:,1]-back(s)); return d,np.median(np.maximum(1,np.diff(np.sort(np.minimum(t[:,0],t[:,1]-back(s))))))
def simulate(nm,W,n,r,clock,rng,burst=False):
    """known picture, W wide; losses at rate r, singly or in runs of 5 on average; order by 'the earlier' of two clocks with the delays seen in season `clock`. Returns colours and true places, in the order found"""
    N=int(round(n/(1-r))); h=int(np.ceil(N/W)); x0=control(nm,W,h)[:N]
    if burst and r>0:
        k=np.ones(N,bool); 
        while k.sum()>n: a=rng.integers(N); k[a:a+rng.geometric(.2)]=0
    else: k=np.zeros(N,bool); k[rng.permutation(N)[:n]]=1
    tr=np.flatnonzero(k); d,beat=clocks(clock); m=len(tr); s=np.arange(m)*beat; pick=lambda v:np.where(rng.random(m)<(v>0).mean(),rng.choice(v[v>0],m),0)   # each clock runs late by itself
    t=np.minimum(s+pick(d),s+pick(-d))+rng.normal(0,1,m); o=np.argsort(t,kind='stable'); return x0[tr[o]],tr[o]

def turned(x,bg,W,p,dl,rate,times=8,hid=None):
    """the layout p (positions, in order) turned by dl columns a row, then all videos placed anew in one best path against the turned picture, `times` times"""
    n=len(x); x=np.ascontiguousarray(x,np.float32); rt=np.full(n,rate,np.float32); h=None if hid is None else np.ascontiguousarray(hid,np.uint8); p=np.asarray(p,int)
    for it in range(times):
        t=np.ascontiguousarray(p+(np.rint(dl*(p-p[n//2])/W).astype(int) if it==0 else 0),np.int32); t=t-t.min()+50; o=np.zeros(n,np.int32); Q.realign(n,x.ctypes.data,bg.ctypes.data,W,t.ctypes.data,rt.ctypes.data,40,15,None if h is None else h.ctypes.data,o.ctypes.data); p=o.astype(int)
    return p-p[0]
def gaps_of(p): return np.ascontiguousarray(p-p[0]-np.arange(len(p)),np.int32)
def slants(x,bg,W,g,rate,grid=(-2.7,-2.1,-1.5,-1.2,-.9,-.6,-.3,0,.3,.6),fine=(-.15,.15),hid=None,rounds=14,moves=100000,seed=1):
    """probability (nats, colours + gaps) of the settled layout for each slant given to the start g; then two finer steps. Returns {slant given: (nats, positions, lost)}"""
    n=len(x); p0=np.arange(n)+g; R={}
    def one(d):
        o,l,w,a=draw(x,W,gaps_of(turned(x,bg,W,p0,d,rate,hid=hid)),D=2,bg=bg,rate=rate,moves=moves,rounds=rounds,keep=5,heat=1.3,seed=seed,hid=hid); return d,float(l[-4:,:2].sum(1).mean()),place(*o[-1]),int(l[-1,2])
    for d,v,p,L in many(one,[(d,) for d in grid]): R[d]=(v,p,L)
    m=max(R,key=lambda d:R[d][0])
    for d,v,p,L in many(one,[(round(m+f_,2),) for f_ in fine]): R[d]=(v,p,L)
    return R

def layout(x,W,hid=None,bg=None,seed=1,grid=(-2.1,-1.3,-.6,0,.5)):
    """all steps for one picture: front reading, slants, drawing. Returns positions, bits, rate, the slant series"""
    n=len(x); bg=density(x) if bg is None else bg; r=scan(x,[W],bg,G=9000 if n>3000 else 3000,hid=hid)[W]; R=slants(x,bg,W,r.g,r.rate,grid=grid,hid=hid,seed=seed); m=max(R,key=lambda d:R[d][0]); return R[m][1],r.gain,r.rate,R
