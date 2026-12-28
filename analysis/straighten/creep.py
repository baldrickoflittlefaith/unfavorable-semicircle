"""creep.py controls | season17 : marks "CREEP" in CHECKS.txt"""
import sys;sys.path.insert(0,'analysis/straighten')
import st; from st import *
src=open(H+'/scrambled.py').read(); exec(src[src.index('OFF='):src.index('def run(')])
def apparent(x,p,W,sel=None,rows=(1,2,5,10)):
    """k with the smallest mean colour difference d rows up, and that difference over random pairs (at k and at 0)"""
    n=len(p); at=np.full(p.max()+1,-1); at[p]=np.arange(n); i=np.arange(n) if sel is None else np.flatnonzero(sel); base=abs(x[i]-x[np.random.default_rng(1).permutation(i)]).sum(1).mean(); o=[]
    for d in rows:
        e=[]
        for k in range(-12,13): q=p[i]-d*W+k; ok=q>=0; v=at[np.clip(q,0,len(at)-1)]; ok&=v>=0; ok[ok]&=(v[ok]>=i.min()); e.append(abs(x[i[ok]]-x[v[ok]]).sum(1).mean()/base)
        e=np.array(e); j=int(e.argmin()); f_=0 if j in(0,24) else (e[j-1]-e[j+1])/(2*(e[j-1]-2*e[j]+e[j+1])+1e-12); o.append((j-12+f_,e[j],e[12]))
    return o
def slant(p,true,W,d=10):
    at=np.full(p.max()+1,-1); at[p]=np.arange(len(p)); i=np.flatnonzero(p>=d*W); a=at[p[i]-d*W]; k=a>=0; return float(np.median(true[i[k]]-true[a[k]]-d*W))/d
def layout(x,W,hid,moves=200000,seed=1):
    bg=density(x); st.MODEL={'wide':'wide','turned':'deep','turnednarrow':'deepnarrow'}.get(st.MODEL,st.MODEL); r=scan(x,[W],bg,D=2,G=9000,hid=hid)[W]
    if st.MODEL!='wide': R=slants(x,bg,W,r.g,r.rate,hid=hid); return max(R.values(),key=lambda v:v[0])[1],r.gain
    o,_,_,_=draw(x,W,r.g,D=2,bg=bg,rate=r.rate,moves=moves,seed=seed,hid=hid); return middle([place(*v) for v in o[::3]],W)[0],r.gain
tell=lambda a:' '.join(f'{v[0]:+.1f}' for v in a)
M=('wide','turned')
if sys.argv[1]=='controls':
    rng=np.random.default_rng(21); A={m:[] for m in M}; K=[]; print('picture loss | apparent k at 1 2 5 10 rows in the true picture | model: true slant, apparent k, upright within 0/1, lost/true, hidden score')
    for r in (.1,.35):
        for nm in CTRL:
            x,tr=simulate(nm,100,5400,r,'17',rng); n=len(x); t=apparent(x,tr,100); K.append(t[3][0]/10); s=f'{nm:8} {r:.2f} | {tell(t)}'
            for m in M:
                st.MODEL=m; hid=np.arange(n)%5==2; p,_=layout(x,100,None); ph,_=layout(x,100,hid); u=up(p,tr,100,100,(0,1)); sl=slant(p,tr,100); L=int(p[-1]-p[0]-n+1); T=int(tr.max()-tr.min()-n+1); h=straight(x,ph,100,hid); A[m].append((abs(sl),u[0],u[1],abs(L-T)/T,h)); s+=f' | {m}: {sl:+.2f}, {tell(apparent(x,p,100))}, {u[0]:.2f}/{u[1]:.2f}, {L}/{T}, {h:.3f}'
            print(s,flush=True)
    for m in M: v=np.array(A[m]); print(f'{m}: mean |true slant| {v[:,0].mean():.2f}, upright within 0 {v[:,1].mean():.3f}, within 1 {v[:,2].mean():.3f}, lost wrong by {v[:,3].mean():.0%}, hidden {v[:,4].mean():.3f}; at 10%: {v[:10,2].mean():.3f}, at 35%: {v[10:,2].mean():.3f}')
    print('apparent slant (k at 10 rows / 10) of the known pictures at their true places:',' '.join(f'{v:+.2f}' for v in K),f'; spread {np.std(K):.2f}')
elif sys.argv[1]=='controls2':
    os.environ['TIMES_TMP']=TMP; sys.path.insert(0,'analysis/season-times'); import common as C2
    L_=[float(v) for v in sys.argv[2:]] or [.1,.35]; rng=np.random.default_rng(21 if len(L_)==2 else 22); A={'turnednarrow':[],'old program':[]}; print('picture loss | hidden score of the true layout | model: true slant, upright within 0/1, lost/true, hidden score')
    for r in L_:
        for nm in CTRL:
            x,tr=simulate(nm,100,5400,r,'17',rng); n=len(x); hid=np.arange(n)%5==2; T=int(tr.max()-tr.min()-n+1); s=f'{nm:8} {r:.2f} | {straight(x,tr,100,hid):.3f}'
            for m in A:
                if m[0]=='t': st.MODEL=m; p,_=layout(x,100,None); st.MODEL=m; ph,_=layout(x,100,hid)
                else: p,ph=(np.arange(n)+C2.fit(x.astype(float),100,None,h,G=3500).astype(int) for h in (np.zeros(n,bool),hid))
                u=up(p,tr,100,100,(0,1)); sl=slant(p,tr,100); L=int(p[-1]-p[0]-n+1); h=straight(x,ph,100,hid); A[m].append((abs(sl),u[0],u[1],abs(L-T)/T,h)); s+=f' | {m}: {sl:+.2f}, {u[0]:.2f}/{u[1]:.2f}, {L}/{T}, {h:.3f}'
            print(s,flush=True)
    for m in A: v=np.array(A[m]); print(f'{m}: mean |true slant| {v[:,0].mean():.2f}, upright within 0 {v[:,1].mean():.3f}, within 1 {v[:,2].mean():.3f}, lost wrong by {v[:,3].mean():.0%}, hidden {v[:,4].mean():.3f}; at 10%: {v[:10,2].mean():.3f}, at 35%: {v[10:,2].mean():.3f}')
else:
    x,_,_=season(17); xf,_,_=season(17,'file'); n=len(x); hid=np.arange(n)%5==2; part=(('all',np.ones(n,bool)),('before 2,600',np.arange(n)<2600),('from 2,600',np.arange(n)>=2600)); W0=[int(v) for v in sys.argv[2:]]
    def line(nm,x,p,ps,W): print(nm,'|',' ; '.join(f'{a}: hidden score {straight(x,ps,W,hid&b):.3f}, apparent k {tell(apparent(x,p,W,b))}, difference at k and at 0 one row up {apparent(x,p,W,b)[0][1]:.3f} {apparent(x,p,W,b)[0][2]:.3f}' for a,b in part),flush=True)
    os.environ['TIMES_TMP']=TMP; sys.path.insert(0,'analysis/season-times'); import importlib; C2=importlib.import_module('common')
    g=np.load('analysis/layout/kept/s17_W100.npz')['g0'].astype(int); f=C2.fit(xf.astype(float),100,None,hid).astype(int); line('old layout, 100, file order (hidden score from its masked refit)',xf,np.arange(n)+g,np.arange(n)+f,100)
    f=C2.fit(x.astype(float),100,None,hid).astype(int); f2=C2.fit(x.astype(float),100,None,np.zeros(n,bool)).astype(int); line('old program, 100, better order',x,np.arange(n)+f2,np.arange(n)+f,100)
    for W in W0:
        for m in M: st.MODEL=m; p,g1=layout(x,W,None,200000); st.MODEL=m; ph,_=layout(x,W,hid,200000); line(f'new, {W}, {m}, {g1:.0f} bits, lost {p[-1]-p[0]-n+1}',x,p,ph,W)
