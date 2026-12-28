# usage: python after.py OUTDIR > after.txt      the follow-ups listed at the end of CHECKS.txt
import sys; sys.path.insert(0,"analysis/shape-views")
from views import *
O=sys.argv[1]; c15,s15=np.cos(np.radians(15)),np.sin(np.radians(15))
print("bigger patches"); 
for n in ("locus-piece","root","dual"):
    U,Q,k=load(n); r0=np.random.default_rng(0); V=Q+r0.uniform(-.5,.5,Q.shape)*k; V=V[r0.choice(len(V),min(len(V),100000),replace=False)]; T=cKDTree(V); r=r0.choice(len(V),6000,replace=False)
    for R in (18,25,35):
        N=[]
        for i in r:
            q=V[T.query_ball_point(V[i],R)]
            if len(q)<25: continue
            q=q-q.mean(0); w,e=np.linalg.eigh(q.T@q/len(q))
            if w[0]<.25*w[1]: N.append(e[:,0])
        A=np.abs(np.array(N).reshape(-1,3)); print("  %-12s patch %d: clear surface %.2f (%d) | facing, side-on, together:"%(n,R,len(A)/len(r),len(A)),", ".join("%s %.2f %.2f %.2f"%(c,f,s,f+s) for c,f,s in zip("red green blue".split(),(A>c15).mean(0),(A<s15).mean(0))) if len(A) else "")
print("BREADTH"); P=S["breadth"](); U=distinct(P); c=np.median(U,0); d=U-c; R=np.linalg.norm(d,axis=1); g=np.ones(3)/3**.5; al=d@g; off=np.linalg.norm(d-al[:,None]*g,axis=1); h=np.histogram(R,np.arange(0,125,5))[0]
print("  centre",c,"points by distance from the centre, steps of 5:",h.tolist()); out=R>72; print("  beyond 72 levels: %d points; within 5 of the black-to-white line %.3f, within 10 %.3f; ends reach %.0f and %.0f"%(out.sum(),(off[out]<5).mean(),(off[out]<10).mean(),al.min(),al.max()))
a=np.degrees(np.arctan2(d@np.array([1,1,-2])/6**.5,d@np.array([1,-1,0])/2**.5)); near=(off>8)&(off<24)&(np.abs(al)>75); print("  angle round the line of points 8 to 24 from it and 75+ along it, 30-degree steps (discs would give peaks):",np.histogram(a[near],np.arange(-180,181,30))[0].tolist())
print("FEND and DUAL: share of 6 x 6 front patches holding points at 1, 2, 3+ depths (gap over 12)")
for n in ("fend","dual"):
    U=distinct(S[n]()); f=(U[:,0]//6*50+U[:,1]//6).astype(int); o=np.argsort(f); f=f[o]; z=U[o,2]; lev=np.array([1+(np.diff(np.sort(q))>12).sum() for q in np.split(z,np.nonzero(np.diff(f))[0]+1)]); print("  %-5s"%n,[round(float(x),2) for x in ((lev==1).mean(),(lev==2).mean(),(lev>2).mean())])
# DIAGONAL seen along its best direction
U,Q,k=load("diagonal"); f=np.array([.70,.50,.51]); f/=np.linalg.norm(f); r=np.cross([0,1,0],f); r/=np.linalg.norm(r); u=np.cross(f,r); Q=Q-Q.mean(0); m=np.abs(np.stack([Q@r,Q@u],1)).max(); Q=Q*(120/m)+128
W=Image.new("RGB",(4*Z+36,Z+34),(24,24,26)); d=ImageDraw.Draw(W)
for i,(l,a) in enumerate((("DIAGONAL, seen along the direction from dark to light",lit(nearest(Q,(r,u,f),4))[0]),("The same from the other side",lit(nearest(Q,(-r,u,-f),4))[0]),("X-ray along that direction",xray(U,Q,(r,u,f))),("Edge-on to it",lit(nearest(Q,(f,u,-r),4))[0]))): d.text((i*(Z+12)+4,6),l,fill="white",font=F(16)); W.paste(im(a),(i*(Z+12),30))
W.save(O+"/diagonal-best-direction.png")
