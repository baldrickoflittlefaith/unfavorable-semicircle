"""lists.py : every list of colors placed in this test, fixed by its name. Program and measures: straighten4/lib4.py, unchanged.
Names: true | turned-K (1-20) | pieces-K (1-10) | moved-K (1-6) | slow-K (1-4) | cycle-K (1-4) | tKK-LL (known picture KK, LL% lost)"""
import sys; A17=sys.argv[:]; sys.argv=[A17[0]]; sys.path.insert(0,'analysis/straighten4')
import lib4; from lib4 import *
sys.argv=A17; H17='analysis/season-17-width'; WS=list(range(60,161,4)); X=colours('17'); NX=len(X)
ROWS=[int(v) for v in np.random.default_rng(1717).integers(60,161,20)]      # row lengths of the turned copies
TRUE={12:84,13:84,14:95,15:95,16:108,17:108,18:120,19:120}; LOSSES=(10,25,40)
COPIES=[n for _,n in sorted([((k-.5)/20,f'turned-{k}') for k in range(1,21)]+[((k-.5)/10,f'pieces-{k}') for k in range(1,11)]+[((k-.5)/6,f'moved-{k}') for k in range(1,7)])]
NULLS=[f'{a}-{k}' for k in range(1,5) for a in ('slow','cycle')]; KNOWN=[f't{k}-{l}' for l in LOSSES for k in TRUE]
ALL=['true']+COPIES+NULLS+KNOWN
def as_season(line):         # exactly the season's colors, by rank along the main axis (as in free-width/free.py)
    r=np.random.default_rng(NX); o=np.empty_like(X); o[np.lexsort((r.random(NX),line))]=X[np.lexsort((r.random(NX),axis(X)))]; return np.ascontiguousarray(o)
def ranks(x): a=axis(x); return np.argsort(np.argsort(a,kind='stable'))/len(a)-.5
def alike(a,top): a=(a-a.mean())/a.std(); return np.array([(a[:len(a)-d]*a[d:]).mean() for d in range(top+1)])
def slow(k):
    """noise with the season's likeness by distance, made to fall only: slow drift, no rows, no cycle (free-width/free.py)"""
    r=np.random.default_rng([6,17,k]); a=ranks(X); m=NX//2; c=np.zeros(2*NX); c[:m]=np.minimum.accumulate(np.maximum([(a[:NX-d]*a[d:]).mean() for d in range(m)],0)); c[NX+1:]=c[1:NX][::-1]
    return as_season(np.fft.irfft(np.fft.rfft(r.normal(size=2*NX))*np.sqrt(np.maximum(np.fft.rfft(c).real,0)),2*NX)[:NX])
def smooth(r,n,s):           # slow random curve, spread 1, that changes over about s places
    v=r.normal(size=n+8*s); z=np.exp(-.5*(np.arange(-4*s,4*s+1)/s)**2); q=np.convolve(v,z,'valid')[:n]; return q/np.sqrt((z**2).sum())
def cycle_parts(k):
    r=np.random.default_rng([8,17,k]); L=np.clip(95+5*smooth(r,NX,300),80,110); ph=2*np.pi*np.cumsum(1/L); c=np.zeros(NX)
    for h in (1,2,3,4): c+=(smooth(r,NX,1900)*np.cos(h*ph)+smooth(r,NX,1900)*np.sin(h*ph))/h
    return c/c.std(),smooth(r,NX,600),smooth(r,NX,4),r.normal(size=NX)
def cycle(k):
    """a color cycle about 95 long whose length wanders (spread 5) and whose pattern changes over about 20 rounds, plus drift, short likeness (over about 4 places) and noise. Shares: least squares to the season's likeness at distances 1 to 130"""
    c,s,q,e=cycle_parts(k); t=alike(ranks(X),130)[1:]; M=np.stack([alike(v,130)[1:] for v in (c,s,q)],1); G=np.arange(0,1.001,.02); best=(9e9,)
    for a in G:
        for b in G[G<=1.001-a]:
            for d in G[G<=1.001-a-b]:
                z=((M@[a,b,d]-t)**2).sum()
                if z<best[0]: best=(z,a,b,d)
    w=[round(float(v),2) for v in best[1:]]; return as_season(sum(np.sqrt(v)*u for v,u in zip(w+[max(0,1-sum(w))],(c,s,q,e)))),w
_C=[]
def cycles():
    """the first four seeds whose lists repeat at 95 places with a likeness of 0.35 or more"""
    k=0
    while len(_C)<4:
        k+=1; y,w=cycle(k); q=alike(ranks(y),95)
        if q[95]>=.35: _C.append((y,k,w,round(float(q[1]),2),round(float(q[95]),2)))
    return _C
def make(nm):
    """colors, true places or None, number c of the choice of hidden videos"""
    if nm=='true': return X,None,1
    a,_,k=nm.partition('-'); k=int(k)
    if a=='turned': return make_copy(X,a,k,ROWS[k-1]),None,100+k
    if a in ('pieces','moved'): return make_copy(X,a,k,100),None,100+k
    if a=='slow': return slow(k),None,1
    if a=='cycle': return cycles()[k-1][0],None,1
    p=int(a[1:]); y,t=picture(load(pd12m('test')[p]),TRUE[p],NX,k/100,np.random.default_rng([9,17,p,k]),'17'); assert len(y)==NX; return as_season(axis(y)),t,1
