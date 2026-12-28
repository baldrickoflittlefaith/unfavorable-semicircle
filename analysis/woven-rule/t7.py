"T7 and T6. Where do the two pictures differ, and is the half level the only difference?   nice PY -B analysis/woven-rule/t7.py > analysis/woven-rule/t7.txt"
from lib import *
import t0
def stats(a,k):
    y,x=np.mgrid[:a.shape[0],:a.shape[1]]; c=cls(a.shape[:2]); b=(y//32)*100+x//32; u=np.unique(b); q=np.concatenate([a/255,((a>100)&(a<156))*1.,(a>200)*1.],2); f=(c==1)|(c==2)
    return u,np.array([q[(b==i)&(c==k)].mean(0)-q[(b==i)&f].mean(0) for i in u])
def changed(a):
    u,A=stats(a,0); _,D=stats(a,3); lim=np.maximum(np.quantile(np.abs(A),.995,axis=0),1/64); return u,(np.abs(A)>lim),(np.abs(D)>lim),D
if __name__=="__main__":
    print("changed blocks (columns: averages of red green blue; share at 128, three channels; share at 255, three channels)")
    for k in list(BOX)+list(PLAIN):
        a=get(k) if k in BOX else PLAIN[k]; u,A,D,d=changed(a); print(k,"| blocks",len(u),"| A",A.any(1).sum(),"| D",D.any(1).sum(),"| D by measure",D.sum(0))
        if k in BOX:
            for r in np.unique(u//100): print("   "," ".join("#" if D[u==i].any() else "." for i in u[u//100==r]))
    print("SHARE OF PIXELS WITH A CHANNEL AT 128, by bands of 16 rows: first / second")
    for k in ("GOLDEN top left","GOLDEN bottom right"):
        a=get(k); c=cls(a.shape[:2]); h=((a>100)&(a<156)).any(2); w=(a>200).any(2)
        for n,q in (("128",h),("255",w)): print(k,n," ".join("%d:%.3f/%.3f"%(y,q[y:y+16][c[y:y+16]<3].mean(),q[y:y+16][c[y:y+16]==3].mean()) for y in range(0,a.shape[0],16)))
    a=get("GOLDEN bottom right"); c=cls(a.shape[:2])
    print("bottom right, rows 160-180 one by one, 128 in first/second:"," ".join("%d:%.3f"%(y,((a[y]>100)&(a[y]<156)).any(1)[c[y]==(3 if y%2 else 0)].mean()) for y in range(150,196)))
    print("COLOURS by region, first and second")
    for k,(r0,r1) in (("GOLDEN bottom right",(0,168)),("GOLDEN bottom right",(176,288)),("GOLDEN top left",(0,128)),("GOLDEN top left",(128,376))):
        a=get(k)[r0:r1].astype(int); c=cls(a.shape[:2]); u,n=np.unique(a.reshape(-1,3),axis=0,return_counts=True); print(k,r0,r1,"; ".join("%s %.4f/%.4f"%(tuple(map(int,t)),(a[c<3]==t).all(1).mean(),(a[c==3]==t).all(1).mean()) for t in u[np.argsort(-n)[:16]]))
    print("T0 ON THE FULL LEVEL ALONE (over 200)")
    for k in ("GOLDEN top left","GOLDEN bottom right"): t0.show(k,(get(k)>200)*255.)
    print("T0 IN GOLDEN bottom right by region"); 
    for r0,r1 in ((0,160),(176,288)): t0.show(f"rows {r0}-{r1}",get("GOLDEN bottom right")[r0:r1]); t0.show(f"rows {r0}-{r1}, over 200",(get("GOLDEN bottom right")[r0:r1]>200)*255.)
