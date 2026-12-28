"""3: does a flat picture hold a moved, turned, scaled or mirrored copy of a part of itself?  Use: python3 -B copies.py [names...] >> copies.txt"""
import sys,numpy as np,time,warnings; warnings.filterwarnings("ignore"); from scipy.ndimage import gaussian_filter,map_coordinates,zoom; from scipy.fft import rfft2,irfft2,next_fast_len
R0,R1=24,38; ANG=np.arange(0,360,10); SC=(.5,.71,1.,1.41)
def prep(p):
    a=p.astype(float); ok=a[...,0]>=0; y=a.mean(2); w=ok.astype(float); s=max(1.,max(y.shape)/256)
    if s>1.01: k=s/2.5; num=gaussian_filter(np.where(ok,y,0),k); den=gaussian_filter(w,k); f=1/s; y=zoom(num/np.maximum(den,.05),f,order=1); w=zoom(den,f,order=1)
    else: num=gaussian_filter(np.where(ok,y,0),.7); den=gaussian_filter(w,.7); y=num/np.maximum(den,.05); w=den
    m=w>.3; lo=gaussian_filter(np.where(m,y,0),8)/np.maximum(gaussian_filter(m.astype(float),8),.05); return np.where(m,y-lo,0),m
yy,xx=np.mgrid[-R1:R1+1,-R1:R1+1]; rr=np.hypot(yy,xx); DISC=(rr<=R0); RING=(rr>R0+1)&(rr<=R1)
def sample(P,c,t,mirror,s,extra=0):                           # the picture round c, turned by t and made s times as large
    x=xx*(-1 if mirror else 1); t=np.deg2rad(t); u=(np.cos(t)*x+np.sin(t)*yy)/s; v=(-np.sin(t)*x+np.cos(t)*yy)/s; return map_coordinates(P,[c[0]+v,c[1]+u],order=1,mode="constant")
def ncc(a,b,m): a=a[m]-a[m].mean(); b=b[m]-b[m].mean(); d=np.sqrt((a*a).sum()*(b*b).sum()); return float((a*b).sum()/d) if d>1e-6 else 0.
def cut(P,q): return map_coordinates(P,[q[0]+yy,q[1]+xx],order=1,mode="constant")
def run(P,M,name):
    H,W=P.shape
    if min(H,W)<60: return None
    L=(next_fast_len(H+2*R0),next_fast_len(W+2*R0)); d=DISC[R1-R0:R1+R0+1,R1-R0:R1+R0+1].astype(float); n=d.sum(); FP=rfft2(P,L); K=lambda F,t: irfft2(F*np.conj(rfft2(t,L)),L)   # value at y,x: disc with its corner there
    s1=K(FP,d); s2=K(rfft2(P*P,L),d); sd=np.sqrt(np.maximum(s2-s1*s1/n,0)); cy,cx=np.arange(H-2*R0),np.arange(W-2*R0); sd=sd[:H-2*R0,:W-2*R0]; fl=np.median(sd[sd>0])*.8; good=sd>fl; sd=np.maximum(sd,1e-9)
    cs=[(y,x) for y in range(R0,H-R0+1,24) for x in range(R0,W-R0+1,24)]; out=[]; YY,XX=np.mgrid[0:H-2*R0,0:W-2*R0]
    for c in cs:
        a=P[c[0]-R0:c[0]+R0+1,c[1]-R0:c[1]+R0+1]
        if a.shape!=d.shape: continue
        a=a*d
        if np.sqrt((a*a).sum())<fl: continue
        far=np.hypot(YY+R0-c[0],XX+R0-c[1])
        for mir in (0,1):
            for s in SC:
                for t in ANG:
                    T=sample(P,c,t,mir,s)[R1-R0:R1+R0+1,R1-R0:R1+R0+1]; T=(T-T[d>0].mean())*d; e=np.sqrt((T*T).sum())
                    if e<fl: continue
                    C=K(FP,T)[:H-2*R0,:W-2*R0]/(sd*e); C=np.where(good&(far>R0),C,-1); j=int(C.argmax()); out.append((float(C.flat[j]),c,(j//C.shape[1]+R0,j%C.shape[1]+R0),int(t),mir,s))
    out.sort(key=lambda o:-o[0]); return out
def refine(P,o):
    v,c,q,t,m,s=o; b=(v,q,t,s)
    for st in ((4,1.06,1),(2,1.03,.5),(1,1.01,.25)):
        for _ in range(3):
            new=b
            for dt in (-st[0],0,st[0]):
                for ds in (1/st[1],1,st[1]):
                    T=sample(P,c,b[2]+dt,m,b[3]*ds)
                    for dy in (-st[2],0,st[2]):
                        for dx in (-st[2],0,st[2]): q2=(b[1][0]+dy,b[1][1]+dx); x=ncc(T,cut(P,q2),DISC); new=(x,q2,b[2]+dt,b[3]*ds) if x>new[0] else new
            if new==b: break
            b=new
    x,q,t,s=b; return x,ncc(sample(P,c,t,m,s),cut(P,q),RING),c,(round(float(q[0]),1),round(float(q[1]),1)),round(float(t)%360,1),m,round(float(s),3)
def judge(P,M,name):
    t0=time.time(); o=run(P,M,name)
    if not o: print(name,"too small or empty",flush=True); return
    top=[]; 
    for x in o:
        if all(np.hypot(x[1][0]-y[1][0],x[1][1]-y[1][1])>30 or np.hypot(x[2][0]-y[2][0],x[2][1]-y[2][1])>30 for y in top): top.append(x)
        if len(top)==5: break
    ref=[refine(P,x) for x in top]; pool=[x for x in o[5:] if x[0]>=.8*top[0][0]] or o[5:405]; g=np.random.default_rng(0); pool=[pool[i] for i in g.permutation(len(pool))[:400]]
    base=np.array([ncc(sample(P,x[1],x[3],x[4],x[5]),cut(P,x[2]),RING) for x in pool]); b=max(ref,key=lambda r:r[1])
    print(f"{name:32s} {P.shape[0]}x{P.shape[1]} disc {b[0]:.2f} ring {b[1]:.2f} | others' rings: 99% {np.quantile(base,.99):.2f}, highest {base.max():.2f} | row,column {b[2]} at {b[3]} turned {b[4]} {'mirrored ' if b[5] else ''}size {b[6]} {'CANDIDATE' if b[1]>=.30 and b[1]>base.max() else ''} | {time.time()-t0:.0f} s; all five:",[(round(r[0],2),round(r[1],2),r[2],r[3],r[4],r[5],r[6]) for r in ref],flush=True)
if __name__=="__main__":
    z=np.load("analysis/shared-sources/set.npz"); names=sys.argv[1:] or z.files
    for n in names:
        if n.startswith("planted"):
            P,M=prep(z["BRILL"]); Q,_=prep(z["LOCK"]); f=float(n.split()[1]); s=P.std()/Q.std()
            for q,t in (((70,80),0),((160,180),70)):
                y,x=np.mgrid[-42:43,-42:43]; r=np.hypot(y,x)<=40; a=np.deg2rad(t); v=map_coordinates(Q,[125-np.sin(a)*x+np.cos(a)*y,125+np.cos(a)*x+np.sin(a)*y],order=1); w=P[q[0]-42:q[0]+43,q[1]-42:q[1]+43]; w[r]=(1-f)*w[r]+f*v[r]*s
        else: P,M=prep(z[n])
        judge(P,M,n)
