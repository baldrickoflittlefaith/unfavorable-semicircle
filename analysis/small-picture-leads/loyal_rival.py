"""Question 3, third round.  python -B loyal_rival.py PICS.npz > loyal_rival.txt"""
import sys, io; sys.argv=[sys.argv[0],sys.argv[1]]
from loyal_lines import *
def G(a,B=16):
    h,w=a.shape[0]//B*B,a.shape[1]//B*B; m=np.stack([a[:h,:w][k::4].reshape(h//B,B//4,w//B,B,3).mean((1,3)).reshape(-1,3) for k in range(4)],1); m=(m-m.mean(0))/(m.std(0)+1e-6); c=lambda i,j:(m[:,i]*m[:,j]).mean(); e,o=(m[:,0]+m[:,2])/2,(m[:,1]+m[:,3])/2
    return (c(0,2)+c(1,3))/2-(c(0,1)+c(1,2)+c(2,3)+c(0,3))/4,float(np.mean([np.corrcoef(e[:,k],o[:,k])[0,1] for k in range(3)]))
def three(a):
    t,_,s=lines(a); b=bands(a); return float(np.max(np.where(s>=7,abs(t),0))),*G(a),sum(n<0 and o>.1 for n,o in b)
P={k:clean(k) for k in ("LOCK","RUN","CLEAN","BROAD","NODE")}; P["HARVEST bottom"]=clean("HARVEST")[330:626,:630]
print("quarters, rows and columns: t with 7 bands, G, likeness of even and odd blocks, bands")
for k,v in q.items(): print("  ",k,[round(x,2) for x in three(v)],[round(x,2) for x in three(v.swapaxes(0,1))])
F=clean("FOND").astype(np.float32).swapaxes(0,1); print("   FOND, columns",[round(x,2) for x in three(F[:192,:224])])
T=three(q["top left"]); R=[]
for i in range(300):
    n=list(P)[i%len(P)]; a=P[n]; y,x=rng.integers(0,a.shape[0]-128),rng.integers(0,a.shape[1]-128); c=a[y:y+128,x:x+128]; ql=int(rng.integers(30,91)); f=io.BytesIO(); Image.fromarray(c).save(f,"JPEG",quality=ql,subsampling=2); c=np.asarray(Image.open(f)).astype(np.float32); m=int(rng.choice([5,10,20])); s=float(rng.choice([.7,1,2]))
    for _ in range(m): c=np.clip(c+(c-gaussian_filter(c,(s,s,0))),0,255)
    R+= [(n,m)+three(c),(n,m)+three(c.swapaxes(0,1))]
v=np.array([r[2:] for r in R]); print("rival, %d (300 crops, both axes):"%len(v))
for n in P: w=np.array([r[2:] for r in R if r[0]==n]); print("  ",n,"99%% of t %.1f, G median %.2f, 99%% %.2f, highest %.2f; even and odd blocks median %.2f, lowest %.2f; most bands %d"%(np.quantile(w[:,0],.99),np.median(w[:,1]),np.quantile(w[:,1],.99),w[:,1].max(),np.median(w[:,2]),w[:,2].min(),w[:,3].max()))
print("   reach top left's t: %.3f, its G: %.3f, both: %.3f, its bands: %.3f"%((v[:,0]>=T[0]).mean(),(v[:,1]>=T[1]).mean(),((v[:,0]>=T[0])&(v[:,1]>=T[1])).mean(),(v[:,3]>=T[3]).mean()))
print("planted weaves of LOYAL's quarters: t, G, even and odd blocks, bands"); k=list(q)
for i in range(4):
    for j in range(i+1,4):
        for ax in (0,1):
            a,b=(q[k[i]],q[k[j]]) if ax==0 else (q[k[i]].swapaxes(0,1),q[k[j]].swapaxes(0,1)); w=np.concatenate([a[:64,None],b[:64,None]],1).reshape(128,128,3); print("   %s + %s, %s:"%(k[i],k[j],("rows","columns")[ax]),[round(x,2) for x in three(w)])
print("grid of 16")
def grid(a,lag):
    "a: lines x places x channels; step between lines i and i+lag by i modulo 16"
    d=np.abs(a[lag:]-a[:-lag]).mean((1,2)); d=d[1:]; i=np.arange(1,1+len(d))%16; m=np.array([d[i==p].mean() for p in range(16)]); p=int(m.argmax()); o=np.delete(m,p); return p,(m[p]-o.mean())/o.std(),m
for n,a in q.items():
    c=np.stack([a[...,0]-a[...,1],a[...,2]-a[...,1]],2)
    for ax,b,lag in (("columns, next",c.swapaxes(0,1),1),("rows, next",c,1),("rows, two apart",c,2),("columns, two apart",c.swapaxes(0,1),2)):
        p,z,m=grid(b,lag); h=b.shape[1]//2; l=[grid(b[rng.permutation(len(b))],lag)[1] for _ in range(1000)]; print("  ",n,ax,"place %d (between lines %d and %d), %.1f spreads; halves %d and %d; luck 99%% %.1f"%(p,p,p+lag,z,grid(b[:,:h],lag)[0],grid(b[:,h:],lag)[0],np.quantile(l,.99)),np.round(m).astype(int).tolist())
