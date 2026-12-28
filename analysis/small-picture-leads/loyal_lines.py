"""Question 3, second round.  python -B loyal_lines.py PICS.npz > loyal_lines.txt"""
import sys, io, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
rng=np.random.default_rng(23); Z=np.load(sys.argv[1]); L=np.fromfile("viewer/composites/one-offs/loyal.rgb",np.uint8).reshape(-1,3)[1:].reshape(256,256,3).astype(np.float32)
q={"top left":L[:128,:128],"top right":L[:128,128:],"bottom left":L[128:,:128],"bottom right":L[128:,128:]}
def lines(a):
    d=a[::2].mean(1)-a[1::2].mean(1); t=d.mean(0)/(d.std(0,ddof=1)/np.sqrt(len(d))); b=np.array([x.mean(0) for x in np.array_split(d,8)]); return t,d.mean(0),np.maximum((b>0).sum(0),(b<0).sum(0))
def blocks(a,B=16,n=1000):
    h,w=a.shape[0]//B*B,a.shape[1]//B*B; m=np.stack([a[:h,:w][k::4].reshape(h//B,B//4,w//B,B,3).mean((1,3)).reshape(-1,3) for k in range(4)],1); m=(m-m.mean(0))/(m.std(0)+1e-6)
    def G(m): c=lambda i,j:(m[:,i]*m[:,j]).mean(); return (c(0,2)+c(1,3))/2-(c(0,1)+c(1,2)+c(2,3)+c(0,3))/4
    k=np.arange(4)[None]; return G(m),np.quantile([G(np.take_along_axis(m,((k+rng.integers(0,4,(len(m),1)))%4)[...,None],1)) for _ in range(n)],.99)
def near(a,d):
    u,v=a[:-d]-a.mean((0,1)),a[d:]-a.mean((0,1)); return float(np.mean((u*v).mean((0,1))/a.var((0,1))))
def bands(a): return [(round(near(a[i:i+16],1),2),round((near(a[i:i+16:2],1)+near(a[i+1:i+16:2],1))/2,2)) for i in range(0,len(a),16)]
def show(n,a):
    for ax,b in (("rows",a),("columns",a.swapaxes(0,1))):
        t,m,s=lines(b); g,l=blocks(b); print("%-34s %-7s even less odd, R G B: %s, t %s, bands of one sign %s | blocks G %.3f (luck %.3f)%s"%(n,ax,np.round(m,1).tolist(),np.round(t,1).tolist(),s.tolist(),g,l," *" if g>l else ""))
clean=lambda k:np.where(Z[k]<0,0,Z[k]).astype(np.uint8)
if __name__=="__main__":
    show("LOYAL whole",L); [show("LOYAL "+k,v) for k,v in q.items()]
    for k in q: print("   bands of 16 rows,",k,"(neighbors; next line of the same half):",bands(q[k]))
    g=clean("GOLDEN-2022").astype(np.float32); show("FOND",clean("FOND").astype(np.float32)); show("LOCK",clean("LOCK").astype(np.float32)); show("BROTHER",clean("BROTHER").astype(np.float32)); show("CLEAN",clean("CLEAN").astype(np.float32)); show("HARVEST bottom",clean("HARVEST")[330:626,:630].astype(np.float32))
    src=[k for k in ("HARVEST","LOCK","BROTHER","GOLDEN-2022","RUN","CLEAN","BROAD")]; T=[]; S7=[]; N=[]
    for i in range(200):
        a=clean(src[i%7]); y,x=rng.integers(0,a.shape[0]-128),rng.integers(0,a.shape[1]-128); c=a[y:y+128,x:x+128]; f=io.BytesIO(); Image.fromarray(c).save(f,"JPEG",quality=int(rng.integers(30,91)),subsampling=2); c=np.asarray(Image.open(f)).astype(np.float32)
        for _ in range(int(rng.choice([5,10,20]))): c=np.clip(c+(c-gaussian_filter(c,(1,1,0))),0,255)
        r=[lines(c),lines(c.swapaxes(0,1))]; t=np.array([abs(z[0]) for z in r]); s=np.array([z[2] for z in r]); T.append(np.nanmax(t)); S7.append(np.nanmax(np.where(s>=7,t,0))); N.append(near(c,1))
    T,S7=np.array(T),np.array(S7); print("rival, 200 sharpened JPEG crops: largest |t| median %.1f, 99%% %.1f, highest %.1f; with 7 of 8 bands of one sign: 99%% %.1f, highest %.1f; neighbors' likeness %.2f to %.2f"%(np.median(T),np.quantile(T,.99),T.max(),np.quantile(S7,.99),S7.max(),min(N),max(N)))
    lim=np.quantile(T,.99); k=list(q); c=np.zeros(4,int); m=0
    for i in range(4):
        for j in range(i+1,4):
            for ax in (0,1):
                a,b=(q[k[i]],q[k[j]]) if ax==0 else (q[k[i]].swapaxes(0,1),q[k[j]].swapaxes(0,1)); o=[]
                for eq in (0,1):
                    bb=b-(b.mean((0,1))-a.mean((0,1)))*eq; w=np.concatenate([a[:64,None],bb[:64,None]],1).reshape(128,128,3); t,_,s=lines(w); G,l=blocks(w); o+=[bool(((abs(t)>lim)&(s>=7)).any()),bool(G>l)]
                c+=o; m+=1; print("   planted %s + %s, %s: fixed lines %s, blocks %s; mean colors made equal: %s, %s"%(k[i],k[j],("rows","columns")[ax],*o))
    print("   found: fixed lines %d, blocks %d; with equal means %d, %d; of %d"%(*c,m))
