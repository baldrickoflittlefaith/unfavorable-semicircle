"Is the strip DUAL as it stands?   python -B analysis/woven-sources/strip.py PICS.npz [part ...]"
from common import *
import sys
NAMES=sys.argv[2:] or ("GOLDEN top right, second","GOLDEN strip, second","GOLDEN strip, first")
Z=np.load(sys.argv[1]); P=parts(Z); D=Z["DUAL"].astype(np.float32); Q={"red":D[...,0],"green":D[...,1],"blue":D[...,2],"brightest":D.max(2)}
for n in NAMES:
    v,m,y0,x0,w=P[n]; h=v.shape[0]; X=np.arange(8,v.shape[1]-8); m=m[:,X].astype(np.float32); k=np.maximum(m.sum(1,keepdims=True),1); use=m.sum(1)>0; A=(np.arange(h)//16)%2==0; R=[]
    T_=dict(targets(v,w)); T_["dark red"]=np.abs(v-np.array([128,0,0])).max(2)<=1
    for tn,t in T_.items():
        t=t[:,X]*m; t=(t-t.sum(1,keepdims=True)/k*m); e=[(t[a]**2).sum() for a in (A,~A)]
        if min(e)<20: continue
        for qn,q in Q.items():
            for fl in (0,1):
                for dx in range(-6,7):
                    c=(x0+X+dx) if not fl else (x0+v.shape[1]-1-X+dx); ok=(c>=0)&(c<769)
                    if not ok.all(): continue
                    s=q[:,c]
                    for dy in range(-y0,769-h-y0+1):
                        b=s[y0+dy:y0+dy+h]*m; b=b-b.sum(1,keepdims=True)/k*m; r=[(t[a]*b[a]).sum()/np.sqrt(ee*(b[a]**2).sum()+1e-9) for a,ee in zip((A,~A),e)]
                        R.append((min(abs(r[0]),abs(r[1])) if r[0]*r[1]>0 else 0,r[0],r[1],tn,qn,fl,dy,dx))
    R.sort(key=lambda r:-r[0]); f=lambda r:"J %.3f (%.3f, %.3f) %s from %s, %s, rows %+d, columns %+d"%(*r[:5],"flipped" if r[5] else "as it is",r[6],r[7]); print("\n"+n,"| settings",len(R))
    for r in R[:4]: print("  ",f(r))
    far=[r for r in R if abs(r[6])>10]; print("   best more than 10 rows away:",f(far[0]),"| ratio %.2f"%(R[0][0]/far[0][0]))
    for fl in (0,1): z=[r for r in R if abs(r[6])<=2 and abs(r[7])<=2 and r[5]==fl]; print("   best in place,","flipped:" if fl else "as it is:",f(z[0]))
