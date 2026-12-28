"Every part against every source, all turns, places, levels.   python -B analysis/woven-sources/search.py PICS.npz OUTDIR SCALE WORKER WORKERS   (SCALE: same, closed, half, panel)   [SOURCES, by commas] [PART]"
from common import *
import sys, time, pickle
from scipy.fft import fft2, ifft2, next_fast_len as L
from numba import njit
@njit(fastmath=True)
def shifts(V,ys,xs):
    "sum of V moved to each square's place"
    n0,n1=V.shape; o=np.zeros((n0,n1),np.float32)
    for k in range(len(ys)):
        for y in range(n0):
            Y=(y+ys[k])%n0; a=xs[k]
            for x in range(n1-a): o[y,x]+=V[Y,x+a]
            for x in range(n1-a,n1): o[y,x]+=V[Y,x+a-n1]
    return o
@njit(fastmath=True)
def score(c,I,ia,ib,VA,VB,den,lo):
    m=len(I); a=np.empty(m,np.float32); b=np.empty(m,np.float32)
    for k in range(m):
        i=I[k]; v=VA[i]*den; w=VB[i]*den
        a[k]=c[i].real*ia[k]/np.sqrt(max(v,lo)); b[k]=-c[i].imag*ib[k]/np.sqrt(max(w,lo))
    return a,b
@njit(fastmath=True)
def tops(a,b,sa,sb):
    j=[0,0,0,0]; t=[-1.,-1.,-1.,-1.]
    for k in range(len(a)):
        p,q=abs(a[k]),abs(b[k]); same=a[k]*b[k]>0
        if same and min(p,q)>t[0]: t[0]=min(p,q); j[0]=k
        if same and min(p/sa,q/sb)>t[1]: t[1]=min(p/sa,q/sb); j[1]=k
        if p>t[2]: t[2]=p; j[2]=k
        if q>t[3]: t[3]=q; j[3]=k
    return j,t
Z=np.load(sys.argv[1]); OUT,SC,w,W=sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5])
CL=SC=="closed"; s=45 if CL else T; PT=parts(Z,CL); S=sources(Z); LV=(48,96,128,160,192,224) if SC=="same" else (96,160,224); CH=("red","green","blue","brightest")
def shrink(a,f):
    if f>=1: return a
    h,wd=a.shape[:2]; return np.asarray(Image.fromarray(np.clip(a,0,255).astype(np.uint8)).resize((max(1,round(wd*f)),max(1,round(h*f))),Image.BOX)).astype(np.int16)
if len(sys.argv)>7: PT={k:v for k,v in PT.items() if k==sys.argv[7]}
K=[]   # turned parts: name, target, turn, A, B, corners
for n,(v,m,y0,x0,pic) in PT.items():
    for tn,t in targets(v,pic).items():
        if tn=="bright" and SC!="same": continue
        (a,b),at=centre(t,m,s)
        if min((a*a).sum(),(b*b).sum())<(2 if len(sys.argv)>7 else 20): continue   # part named: weaker detail allowed
        h,wd=a.shape
        for u in range(8):
            A,B=[np.ascontiguousarray(turn(q,u)) for q in (a,b)]; mk=[np.zeros((h,wd),bool) for _ in (0,1)]
            for k in (0,1):
                for (y,x) in at[k]: mk[k][y,x]=1
                q=np.zeros((h,wd),int)
                for i,(y,x) in enumerate(at[k]): q[y:y+s,x:x+s]=i+1
                q=turn(q,u); mk[k]=tuple((int(np.argwhere(q==i+1)[:,0].min()),int(np.argwhere(q==i+1)[:,1].min())) for i in range(len(at[k])))
            K.append((n,pic,tn,u,A,B,mk,m.mean()))
jobs=[]
for n,a in S.items():
    if SC=="panel":
        for p in sorted({v.shape[1] for v,*_ in PT.values()}):
            if p<a.shape[1]*.98: jobs.append((n+" @%d"%p,shrink(a,p/a.shape[1]),p))
    else: jobs.append((n,shrink(a,.5) if SC=="half" else a,None))
if len(sys.argv)>6 and sys.argv[6]: jobs=[j for j in jobs if j[0] in sys.argv[6].split(',')]
jobs.sort(key=lambda j:-j[1].shape[0]*j[1].shape[1]); jobs=jobs[w::W]
def box(a,h,wd):
    "sums over h x wd boxes starting at each place, wrapped round"
    c=np.cumsum(np.concatenate([np.zeros((1,a.shape[1])),a,a[:h-1]] if h>1 else [np.zeros((1,a.shape[1])),a]),0); a=c[h:]-c[:-h]
    c=np.cumsum(np.concatenate([np.zeros((a.shape[0],1)),a,a[:,:wd-1]] if wd>1 else [np.zeros((a.shape[0],1)),a],1),1); return c[:,wd:]-c[:,:-wd]
for name,a,only in jobs:
    if os.path.exists(f"{OUT}/{SC}-{name.replace(chr(32),chr(95))}.pkl"): continue
    t0=time.time(); res={}; tried=0; H,Wd=a.shape[:2]; base=name.split(" @")[0]
    allk=[k for k in K if k[1]!=base and (only is None or PT[k[0]][0].shape[1]==only)]
    if not allk: continue
    for shp in sorted({k[4].shape for k in allk}):
        use=[k for k in allk if k[4].shape==shp]
        n=(L(H+shp[0]),L(Wd+shp[1])); val=np.zeros(n,np.float32); val[:H,:Wd]=1; fv=fft2(val); q=np.where(a<0,0,a); q=np.dstack([q,q.max(2)])
        pre=[]; cov={}
        for (pn,pic,tn,u,A,B,mk,den) in use:
            z=np.zeros(n,np.complex64); z[:A.shape[0],:A.shape[1]]=A+1j*B; f=np.conj(fft2(z)).astype(np.complex64); e=np.zeros(n,np.complex64); e[:A.shape[0],:A.shape[1]]=A*A+1j*B*B
            c=ifft2(fv*np.conj(fft2(e))); ea,eb=float((A*A).sum()),float((B*B).sum()); ca,cb=c.real,-c.imag; ok=(ca>.4*ea)&(cb>.4*eb)
            h,wd=A.shape; yy=np.arange(n[0]); yy=np.where(yy>=H,yy-n[0],yy); xx=np.arange(n[1]); xx=np.where(xx>=Wd,xx-n[1],xx); ok&=((yy+h/2>=0)&(yy+h/2<=H))[:,None]&((xx+wd/2>=0)&(xx+wd/2<=Wd))[None,:]
            if ok.sum()<9: pre.append(None); continue
            I=np.flatnonzero(ok); pre.append((f,I,(1/np.sqrt(np.maximum(ca.ravel()[I],1))).astype(np.float32),(1/np.sqrt(np.maximum(cb.ravel()[I],1))).astype(np.float32),yy,xx))
        if not any(p is not None for p in pre): continue
        lay=sorted({k[6][i]+("",) for k,p in zip(use,pre) if p is not None for i in (0,1)},key=str)
        for ci,cn in enumerate(CH):
            lvs=[l for l in LV if .01<=(q[...,ci]>=l).mean()<=.99]
            if len(lvs)<2: lvs=sorted({int(np.quantile(q[...,ci],f)) for f in (.25,.5,.75)}-{0})
            for lv in lvs:
                b=(q[...,ci]>=lv); fr=b.mean()
                if not .003<=fr<=.997: continue
                x=np.full(n,fr); x[:H,:Wd]=b; fx=fft2(x.astype(np.float32)).astype(np.complex64); R=box(x,1,s); C=box(x,s,1); V=box(x*x,s,s)-box(R*R,s,1)/s-box(C*C,1,s)/s+box(x,s,s)**2/s/s; V=np.maximum(V,0).astype(np.float32); VS={}
                for l in lay: VS[l]=shifts(V,np.array([q_[0] for q_ in l[:-1]]),np.array([q_[1] for q_ in l[:-1]])).ravel()
                for (pn,pic,tn,u,A,B,mk,den),p in zip(use,pre):
                    if p is None: continue
                    f,I,ia,ib,yy,xx=p; c=ifft2(fx*f,overwrite_x=True).ravel(); RA,RB=score(c,I,ia,ib,VS[mk[0]+("",)],VS[mk[1]+("",)],den,.01*s*s*den*len(mk[0]))
                    st=max(1,len(I)//4000); sa,sb=[max(float(np.median(np.abs(q_[::st])))/.6745,1/np.sqrt(s*s*den*len(mk[e_]))) for e_,q_ in enumerate((RA,RB))]; tried+=len(I); D_=res.setdefault(pn,{}); js,ts=tops(RA,RB,sa,sb)
                    for key,k,v in zip("JZAB",js,ts):
                        if v>0 and (key not in D_ or v>D_[key][0]):
                            y,xo=divmod(int(I[k]),n[1]); Y,X=yy[I//n[1]],xx[I%n[1]]; far=(abs(Y-yy[y])>12)|(abs(X-xx[xo])>12)
                            M={"J":lambda:np.where(RA*RB>0,np.minimum(abs(RA),abs(RB)),0),"Z":lambda:np.where(RA*RB>0,np.minimum(abs(RA)/sa,abs(RB)/sb),0),"A":lambda:abs(RA),"B":lambda:abs(RB)}[key]()
                            D_[key]=(float(v),int(yy[y]),int(xx[xo]),u,tn,cn,lv,float(RA[k]),float(RB[k]),float(RA[k]/sa),float(RB[k]/sb),float(M[far].max()/v) if far.any() else 0)
    pickle.dump((name,a.shape,tried,res),open(f"{OUT}/{SC}-{name.replace(' ','_')}.pkl","wb")); print(name,a.shape,"places x settings %.2e"%tried,"%.0f s"%(time.time()-t0),flush=True)
