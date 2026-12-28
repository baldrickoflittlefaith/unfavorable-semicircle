"The green and yellow lines of the panel, traced without a map: are they arcs from few points? usage: lines.py EARTH.npz OUT.npz"
import sys, math, numpy as np
from scipy.ndimage import gaussian_filter as gf, map_coordinates as mc, binary_dilation
from scipy.interpolate import LSQUnivariateSpline
import shapes as S
h,w=288,382
def ridge(gr,cl,s=2.5):
    d=gf(gr*~cl*1.,s); yy,xx,xy=gf(gr*~cl*1.,s,(2,0)),gf(gr*~cl*1.,s,(0,2)),gf(gr*~cl*1.,s,(1,1)); m=(xx+yy)/2; q=np.hypot((xx-yy)/2,xy)
    return np.maximum(-(m-q),0),.5*np.arctan2(2*xy,xx-yy)           # strength; direction along the line
def trace(gr,cl,thr=None,low=.35,gap=5,minlen=25):
    st,_=ridge(gr,cl); a=gf(np.sin(2*_)*st,1.5); b=gf(np.cos(2*_)*st,1.5); an=.5*np.arctan2(a,b); thr=thr or np.percentile(st[st>1e-5],90); used=np.zeros((h,w),bool); out=[]
    v=lambda A,p,o=1: mc(A,[[p[0]],[p[1]]],order=o,mode="constant")[0]
    for i in np.argsort(-st.ravel()):
        if st.flat[i]<thr: break
        p0=np.array(divmod(i,w),float)
        if used[int(p0[0]),int(p0[1])]: continue
        arms=[]
        for sg in (1,-1):
            t=an[int(p0[0]),int(p0[1])]; d=sg*np.array([math.sin(t),math.cos(t)]); p=p0.copy(); arm=[]; miss=0; pend=[]
            while True:
                p=p+2*d; n=np.array([-d[1],d[0]]); o=np.arange(-2,2.1,.5); s=[v(st,p+k*n)-.02*thr*abs(k) for k in o]; p=p+.6*o[int(np.argmax(s))]*n
                if not(0<=p[0]<h and 0<=p[1]<w) or used[int(p[0]),int(p[1])]: break
                if v(st,p)<low*thr: miss+=1; pend.append(p.copy())
                else: arm+=pend+[p.copy()]; pend=[]; miss=0
                if miss>gap or len(arm)>400: break
                if miss==0:
                    t=an[int(p[0]),int(p[1])]; e=np.array([math.sin(t),math.cos(t)]); e=e if e@d>0 else -e
                    if e@d<.5: break
                    d=.6*d+.4*e; d/=np.hypot(*d)
            arms.append(arm)
        c=np.array(arms[1][::-1]+[p0]+arms[0]); m=np.zeros((h,w),bool); m[c[:,0].astype(int),c[:,1].astype(int)]=True; used|=binary_dilation(m,iterations=4)
        if len(c)*2>=minlen: out.append(c)
    return out
def fits(c,dots):
    "scatter (pixels) of the line's dots about: straight, circle, parabola, free curve; all with the loss of freedom counted"
    q=np.array([np.hypot(*(c-p).T).min() for p in dots]); P=dots[q<4.5]; n=len(P)
    if n<12: return None
    e=c[-1]-c[0]; e=e/max(np.hypot(*e),1e-6); f=np.array([-e[1],e[0]]); x=(P-c[0])@e; y=(P-c[0])@f; r=[]
    for k in (1,2):
        best=9e9
        for a in ([0.] if k==1 else np.radians(np.arange(-40,41,5))):
            xx,yy=x*math.cos(a)+y*math.sin(a),-x*math.sin(a)+y*math.cos(a); z=np.polyfit(xx,yy,k); sl=np.polyval(np.polyder(z),xx); best=min(best,((yy-np.polyval(z,xx))**2/(1+sl*sl)).sum())
        r.append(math.sqrt(best/(n-k-1-(k==2))))
    A=np.c_[x,y,np.ones(n)]; z=np.linalg.lstsq(A,-(x*x+y*y),rcond=None)[0]; cx,cy=-z[0]/2,-z[1]/2; R=math.sqrt(max(cx*cx+cy*cy-z[2],1)); circ=math.sqrt(((np.hypot(x-cx,y-cy)-R)**2).sum()/(n-3))
    s=np.r_[0,np.hypot(*np.diff(c,axis=0).T).cumsum()]; g=[gf(c[:,k],4,mode="nearest") for k in (0,1)]; near=np.array([np.argmin(np.hypot(*(c-p).T)) for p in P]); t=np.gradient(np.array(g),axis=1); t/=np.hypot(*t)+1e-9
    off=np.array([(P[i]-np.array([g[0][j],g[1][j]]))@np.array([-t[1][j],t[0][j]]) for i,j in enumerate(near)]); free=[]
    u=s[near]+np.arange(n)*1e-6; o=np.argsort(u); u,off=u[o],off[o]; kn=np.arange(25,s[-1]-15,25); kn=[k for k in kn if (u<k).sum()>5 and (u>k).sum()>5]; good=[]
    for k in kn:
        if not good or ((u>good[-1])&(u<k)).sum()>4: good.append(k)
    try: sp=LSQUnivariateSpline(u,off,good,k=3); fr=math.sqrt(((off-sp(u))**2).sum()/max(n-4-len(good),1))
    except Exception: fr=off.std()
    return dict(dots=n,length=float(s[-1]),straight=r[0],circle=circ,parabola=r[1],free=fr,ends=[c[0].tolist(),c[-1].tolist()])
def common(E,k=3,rad=6):
    E=np.array(E); left=np.ones(len(E),bool); got=0
    cand=np.vstack([E,(E[:,None]+E[None]).reshape(-1,2)/2])
    for _ in range(k):
        m=(np.hypot(*(cand[:,None]-E[None]).transpose(2,0,1))<=rad)&left; j=m.sum(1).argmax()
        if m[j].sum()<2: break
        got+=m[j].sum(); left&=~m[j]
    return got/len(E)
def study(gr,cl,name,show=False):
    L=trace(gr,cl); dots=np.argwhere(gr&~cl).astype(float); F=[(c,f) for c in L if (f:=fits(c,dots))]
    if not F: print(name,"no lines"); return None,F
    ok=np.array([min(f["circle"],f["parabola"],f["straight"])<=1.25*f["free"] for _,f in F]); E=[e for _,f in F for e in f["ends"]]; g=common(E); rng=np.random.default_rng(3)
    nul=[common(np.array(E)+rng.uniform(-40,40,(len(E),2))) for _ in range(400)]; p=(np.sum(np.array(nul)>=g)+1)/401
    if show:
        for c,f in F: print("  line from row %3d col %3d to row %3d col %3d"%tuple(int(v) for e in f["ends"] for v in e),"length %3d, %3d dots; scatter: straight %.2f circle %.2f parabola %.2f free %.2f"%(f["length"],f["dots"],f["straight"],f["circle"],f["parabola"],f["free"]))
    print(f"{name}: {len(F)} lines, {ok.mean():.0%} as smooth as one arc, longer than 60 pixels {np.mean([o for o,(c,f) in zip(ok,F) if f['length']>60] or [0]):.0%}; ends in 3 or fewer common points {g:.0%} (chance p {p:.3f}); missile marks {'PASS' if ok.mean()>=.8 and g>=.5 and p<=.05 else 'fail'}")
    return (ok.mean(),g,p),F
if __name__=="__main__":
    t,red,gr,cl=S.targets(S.P["PANEL"],True); r,F=study(gr,cl,"PANEL",True)
    np.savez(sys.argv[2],**{f"l{i}":c for i,(c,_) in enumerate(F)}); per=np.sum([f["dots"] for _,f in F])/np.sum([f["length"] for _,f in F]); print("dots per pixel of line",round(per,2))
    rng=np.random.default_rng(11); zero=np.zeros((h,w),bool)
    def draw(curves):
        m=zero.copy()
        for c in curves:
            n=rng.poisson(per*np.hypot(*np.diff(c,axis=0).T).sum()); q=c[rng.integers(0,len(c),n)]+rng.normal(0,1.2,(n,2)); q=q[(q[:,0]>=0)&(q[:,0]<h)&(q[:,1]>=0)&(q[:,1]<w)].astype(int); m[q[:,0],q[:,1]]=True
        return m
    for k in range(10):      # ours: arcs from 1-3 bases, to 1-3 targets
        A=rng.uniform((180,30),(270,350),(rng.integers(1,4),2)); B=rng.uniform((20,30),(110,350),(3,2)); cs=[]; u=np.linspace(0,1,400)[:,None]
        for _ in range(12): a,b=A[rng.integers(len(A))],B[rng.integers(3)]; e=b-a; cs.append(a+u*e+4*u*(1-u)*rng.uniform(-.35,.35)*np.array([-e[1],e[0]]))
        study(draw(cs),zero,f"ours, missile arcs {k}")
    ln=np.load(sys.argv[1])["lines"].astype(np.float32)
    for k,(lo,la) in enumerate([(12,49),(20,45),(5,45),(25,52),(105,20),(45,38),(10,10),(30,-10),(-60,-10),(70,40)]):   # ours: real borders and rivers, 1,900 km wide
        x=((lo+180)*10+np.arange(-w/2,w/2)*.05/.1*(1/math.cos(math.radians(la)))*.9); y=((90-la)*10+np.arange(-h/2,h/2)*.45); im=mc(ln,np.meshgrid(y,x,indexing="ij"),order=1); im=gf(im,1)
        study(rng.random((h,w))<np.clip(im/ max(im.max(),1e-6),0,1)*per*.45,zero,f"ours, real borders at {lo},{la}")
