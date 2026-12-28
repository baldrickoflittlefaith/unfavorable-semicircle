"Q2: average the dots. Writes the smooth pictures, enlarged. Brightness is raised so the brightest 0.5% is white; the hue is not touched."
from neigh import *
D="analysis/dithering/"
def nsm(a,w,s):
    n=gaussian_filter(w.astype(np.float32),s,mode="constant"); return np.dstack([gaussian_filter(a[...,k]*w.astype(np.float32),s,mode="constant")/np.maximum(n,1e-6) for k in range(3)])
def save(n,x,z=2,lift=True):
    if lift: x=x*255/max(np.percentile(x.max(2),99.5),1)
    x=np.clip(255*(np.clip(x,0,255)/255)**.7,0,255).astype(np.uint8); Image.fromarray(x).resize((x.shape[1]*z,x.shape[0]*z),Image.BICUBIC).save(D+n+".png")
A={k:v.astype(np.float32) for k,v in P.items()}
one=lambda a:np.ones(a.shape[:2],bool)
for k in ("GOLDEN TL","GOLDEN BL","GOLDEN BR","GOLDEN strip","HARVEST TR","HARVEST bottom","JALVINSACH","RAPID"): save("smooth-"+k.lower().replace(" ","-"),nsm(A[k],one(A[k]),2.))
a=A["GOLDEN TR"];M=np.zeros(a.shape[:2],bool);M[1::2,1::2]=1
save("smooth-golden-tr-grid",nsm(a,M,1.6));save("smooth-golden-tr-between",nsm(a,~M,1.6))
a=H7[2:320,0:373].astype(np.float32);M=np.zeros(a.shape[:2],bool);M[1::2,1::2]=1
save("smooth-harvest-tl-grid",nsm(a,M,1.6));save("smooth-harvest-tl-between",nsm(a,~M,1.6))
w=H7[330:626,0:631].astype(np.float32);b=np.percentile(w.max(2),97,axis=1);
save("smooth-harvest-bottom-rows-evened",nsm(w*(255/np.maximum(b,40))[:,None,None],one(w),2.),lift=False)
