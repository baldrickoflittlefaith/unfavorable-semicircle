"""Question 3: is a second picture woven into LOYAL?  python -B loyal_weave.py PICS.npz > loyal_weave.txt    PICS.npz: python3 -I analysis/speckle/build.py PICS.npz"""
import sys, re, numpy as np
from scipy.ndimage import gaussian_filter
rng=np.random.default_rng(17); NL=1000
Z=np.load(sys.argv[1]); L=np.fromfile("viewer/composites/one-offs/loyal.rgb",np.uint8).reshape(-1,3)[1:].reshape(256,256,3).astype(np.float32)
# measures A1 and A2 of weave.py, taken from that file unchanged (its functions only)
t=open("analysis/weaves/weave.py").read(); a=t.index('KIND={'); b=t.index('S={"GOLDEN"'); ns={"np":np,"rng":np.random.default_rng(7)}; exec(t[a:b],ns)
def blocks(a,B=16):
    "rows as lines. likeness of block means between the classes of line modulo 4; luck by sliding the classes in each block"
    h,w=a.shape[0]//B*B,a.shape[1]//B*B; m=a[:h,:w].reshape(h//B,B//4,4,w//B,B,3).mean((1,4)).transpose(0,2,1,3).reshape(h//B*(w//B),4,3) if False else np.stack([a[:h,:w][k::4].reshape(h//B,B//4,w//B,B,3).mean((1,3)).reshape(-1,3) for k in range(4)],1)
    def G(m):
        z=m-m.mean(0); z=z/np.sqrt((z**2).mean(0)+1e-6); c=lambda i,j:(z[:,i]*z[:,j]).mean(); return (c(0,2)+c(1,3))/2-(c(0,1)+c(1,2)+c(2,3)+c(0,3))/4,(c(0,2)+c(1,3))/2,(c(0,1)+c(1,2)+c(2,3)+c(0,3))/4
    g=G(m); k=np.arange(4)[None]; q=[]
    for _ in range(NL): s=(k+rng.integers(0,4,(len(m),1)))%4; q.append(G(np.take_along_axis(m,s[...,None],1))[0])
    return g,np.quantile(q,.99)
def like(a,dy,dx):
    h,w,_=a.shape; u=a[:h-dy,max(0,-dx):w-max(0,dx)]; v=a[dy:,max(0,dx):w-max(0,-dx)]; r=[]
    for c in range(3): x,y=u[...,c]-u[...,c].mean(),v[...,c]-v[...,c].mean(); r.append((x*y).mean()/np.sqrt((x*x).mean()*(y*y).mean()+1e-9))
    return np.mean(r)
def pixels(a):
    T=np.array([[like(a,d,x) for x in range(-2,3)] for d in range(1,51)]); T=T-np.median(T[19:]); o=(T[[0,2,4]]**2).sum(); e=(T[[1,3,5]]**2).sum(); f=np.array([(T[[i,i+2,i+4]]**2).sum() for i in range(19,46)]); return T[:6,2],e,o,f.max()
def judge(a,quiet=False):
    r=[]
    for ax,b in (("rows",a),("columns",a.swapaxes(0,1))):
        (g,s,n),q=blocks(b); T,e,o,f=pixels(b); w1=g>q; w2=e>f and o<=f; r.append((ax,g,s,n,q,w1,T,e,o,f,w2))
    F=ns["fields"](a); s=ns["score"](F,"both 2"); w3=s is not None and (s["e1"]>s["m1"] or s["e2"]>s["m2"]); return r,s,w3
def show(n,a):
    r,s,w3=judge(a); print("==",n,a.shape[1],"x",a.shape[0])
    for ax,g,s_,nb,q,w1,T,e,o,f,w2 in r: print("   %-7s blocks: two apart %.2f, neighbors %.2f, G %.3f (99%% luck %.3f)%s | moves 1 to 6: %s | even %.4f odd %.4f luck %.4f%s"%(ax,s_,nb,g,q," *" if w1 else "",np.round(T,3).tolist(),e,o,f," *" if w2 else ""))
    if s: print("   one of four: like its own kind %.3f (chance to %.3f), stands out %.3f (chance to %.3f)%s"%(s["e1"],s["m1"],s["e2"],s["m2"]," *" if w3 else ""),flush=True)
def sharpen(a,n=10):
    for _ in range(n): a=np.clip(a+1.0*(a-gaussian_filter(a,(1,1,0))),0,255)
    return a.astype(np.float32)
q={"top left":L[:128,:128],"top right":L[:128,128:],"bottom left":L[128:,:128],"bottom right":L[128:,128:]}
if __name__=="__main__":
    print("LOYAL"); show("whole",L); [show(k,v) for k,v in q.items()]
    print("\nKNOWN WOVEN"); g=np.where(Z["GOLDEN-2022"]<0,0,Z["GOLDEN-2022"]).astype(np.float32); H=np.where(Z["HARVEST"]<0,0,Z["HARVEST"])[:,np.arange(750)%15!=8].astype(np.float32); z=lambda k:np.where(Z[k]<0,0,Z[k]).astype(np.float32)
    show("FOND",z("FOND")); show("GOLDEN bottom right",g[386:674,386:768]); show("HARVEST top left",H[138:320,0:372])
    print("\nKNOWN PLAIN"); [show(k,z(k)) for k in ("LOCK","BROTHER","RAPID","CLEAN")]; show("HARVEST bottom",H[330:626,0:630]); show("HARVEST bottom, sharpened ten times",sharpen(H[330:586,0:256])); show("LOCK, sharpened ten times",sharpen(z("LOCK")))
    print("\nPLANTED: two quarters of LOYAL in alternate lines"); k=list(q); n=[0,0,0]; m=0
    for i in range(4):
        for j in range(i+1,4):
            for ax in (0,1):
                a,b=(q[k[i]],q[k[j]]) if ax==0 else (q[k[i]].swapaxes(0,1),q[k[j]].swapaxes(0,1)); w=np.empty_like(a); w=np.concatenate([a[:64,None],b[:64,None]],1).reshape(128,128,3); w=w if ax==0 else w.swapaxes(0,1)
                r,s,w3=judge(w); x=r[ax]; m+=1; n[0]+=x[5]; n[1]+=x[10]; n[2]+=x[5] or x[10]
                print("   %s + %s, %s: G %.3f (%.3f)%s | even %.4f odd %.4f luck %.4f%s"%(k[i],k[j],x[0],x[1],x[4]," *" if x[5] else "",x[7],x[8],x[9]," *" if x[10] else ""))
    print("   found by blocks %d, by pixels %d, by either %d of %d"%(*n,m)); print("PLANTED: one quarter of LOYAL as one pixel of four in another"); c=0;m=0
    for i in range(4):
        for j in range(4):
            if i!=j:
                w=q[k[i]].copy(); w[1::2,1::2]=q[k[j]][:64,:64]; r,s,w3=judge(w); c+=w3; m+=1; print("   %s in %s: like its own kind %.3f (%.3f), stands out %.3f (%.3f)%s"%(k[j],k[i],s["e1"],s["m1"],s["e2"],s["m2"]," *" if w3 else ""))
    print("   found %d of %d"%(c,m))
