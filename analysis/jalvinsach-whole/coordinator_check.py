"""Were JALVINSACH's rows moved? A separate test.   python3 -B analysis/jalvinsach-whole/coordinator_check.py > analysis/jalvinsach-whole/coordinator_check.txt
The streak has a dark band on each side. In each row the left border and the right border are found by themselves, from dots that do not overlap. Moved rows: the two borders wander together from row to row, by about the same amount. Rows that were not moved: each border wanders only by the luck of its own dots, and the two are unrelated.
Mark, set before running: correlation of the two wanderings, slow bends taken off, at least 0.3 in rows 45 to 250 and above all of 2,000 shuffles; and in made pictures with unmoved rows under 0.2 in 95% of 200."""
import numpy as np,glob
from numpy.lib.stride_tricks import sliding_window_view as sw
a=np.fromfile(glob.glob('viewer/composites/**/jalvinsach*.rgb',recursive=True)[0],np.uint8).reshape(250,1000,3).max(2)>60
H=np.ones(1000,bool); H[6::12]=False       # leave out the grid's columns (7, 19, 31 ... counted from 1)
rows=np.array([r for r in range(44,250) if r%12!=6])   # and its rows
def path(M):                                 # middle of the streak: best parabola through a smooth map
    S=np.array([np.convolve(M[max(0,r-6):r+7].mean(0),np.ones(15)/15,'same') for r in range(250)]); R=np.arange(44,250)
    best=(-9,)
    for x0 in range(80,150,3):
        for x1 in range(240,310,3):
            for b in range(-24,25,4):
                t=(R-44)/205; c=x0+(x1-x0)*t+b*4*t*(1-t); i=c.astype(int); v=S[R,i].mean()-.5*(S[R,i-26].mean()+S[R,np.minimum(i+26,999)].mean())
                if v>best[0]: best=(v,x0,x1,b)
    return best
def borders(M,p):
    _,x0,x1,b=p; out=[]
    for r in rows:
        t=(r-44)/205; c=int(round(x0+(x1-x0)*t+b*4*t*(1-t))); o=[]
        L=M[r,c-70:c]&H[c-70:c]; Q=(M[r,c:c+70]&H[c:c+70])[::-1]          # each side runs from the dark band to the middle of the streak; no dot is in both
        for side in (L,Q):
            n=70; k=np.arange(20,66); cs=np.r_[0,np.cumsum(side)]; best=[]
            for e in k:                                                    # dark for 20 places before the border e, bright after it
                d=cs[e]-cs[max(0,e-20)]; g=cs[n]-cs[e]; best.append(d*np.log(.02/.28)+(20-d)*np.log(.98/.72)+0*g)
            o.append(k[int(np.argmax(np.array(best)+1e-6*k))])
        out.append((o[0],-o[1]))
    return np.array(out,float)
def wander(v): 
    k=np.ones(21)/21; m=np.convolve(np.pad(v,10,'reflect'),k,'valid'); return v-m
def corr(M,p): b=borders(M,p); return np.corrcoef(wander(b[:,0]),wander(b[:,1]))[0,1],b
p=path(a); c,b=corr(a,p); print('streak: column %d at row 45, %d at row 250, bend %d'%(p[1],p[2],p[3])); rng=np.random.default_rng(4)
w=[wander(b[:,i]) for i in (0,1)]; z=[np.corrcoef(w[0],rng.permutation(w[1]))[0,1] for _ in range(2000)]
print('correlation of the two borders: %.3f ; shuffles at most %.3f ; spread of the wandering %.1f and %.1f columns'%(c,max(z),w[0].std(),w[1].std()))
R=np.arange(250); t=(R-44)/205; mid=p[1]+(p[2]-p[1])*t+p[3]*4*t*(1-t); X=np.arange(1000)[None]-mid[:,None]
D=np.zeros(200); cnt=np.zeros(200)            # density against distance from the streak, from the rows as they stand
for r in rows:
    q=(X[r]+100).astype(int); ok=(q>=0)&(q<200)&H; np.add.at(D,q[ok],a[r][ok]); np.add.at(cnt,q[ok],1)
D/=np.maximum(cnt,1); P=np.where((X>=-100)&(X<99),D[np.clip((X+100).astype(int),0,199)],.15)
u=np.array([corr(rng.random(P.shape)<P,p)[0] for _ in range(200)]); print('made pictures, rows not moved: middle %.3f, 95%% under %.3f, highest %.3f'%(np.median(u),np.quantile(u,.95),u.max()))
sh=rng.integers(-25,26,250); v=[]
for _ in range(50):
    M=rng.random(P.shape)<P; v.append(corr(np.array([np.roll(M[r],sh[r]) for r in range(250)]),p)[0])
print('made pictures, rows moved by -25 to 25: middle %.3f, lowest %.3f'%(np.median(v),min(v)))
