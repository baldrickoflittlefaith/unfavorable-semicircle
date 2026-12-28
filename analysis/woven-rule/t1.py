"T1. Is the second picture shifted, resized or bent?   nice PY -B analysis/woven-rule/t1.py > analysis/woven-rule/t1.txt"
from lib import *
S=16
def maps(a,k,s=1.5):
    "smoothed on the full lattice: the first picture from B and C, the other from class k; broad light (12) off"
    c=cls(a.shape[:2]); o=[]
    for m in ((c==1)|(c==2),c==k): q=np.concatenate([a,a@np.float32([[.299],[.587],[.114]])],2); o.append(smooth(q,m,s)-smooth(q,m,12))
    return o
def corr(f,d,box):
    "likeness of d inside the box with f moved by every shift; shift (i,j): the thing at (y,x) in d lies at (y+i,x+j) in f"
    y0,y1,x0,x1=box; h,w=f.shape; r=np.full((2*S+1,2*S+1),np.nan)
    for i in range(-S,S+1):
        for j in range(-S,S+1):
            a0,a1,b0,b1=max(y0,-i),min(y1,h-i),max(x0,-j),min(x1,w-j)
            if (a1-a0)*(b1-b0)<.6*(y1-y0)*(x1-x0): continue
            u=d[a0:a1,b0:b1]; v=f[a0+i:a1+i,b0+j:b1+j]; u=u-u.mean(); v=v-v.mean(); r[i+S,j+S]=(u*v).sum()/np.sqrt((u*u).sum()*(v*v).sum()+1e-6)
    return r
def peak(r):
    i,j=np.unravel_index(np.nanargmax(r),r.shape); p=[]
    for t,(a,b,c) in ((i,(r[max(i-1,0),j],r[i,j],r[min(i+1,2*S),j])),(j,(r[i,max(j-1,0)],r[i,j],r[i,min(j+1,2*S)]))): d=a-2*b+c; p.append(t-S+(0.5*(a-c)/d if np.isfinite(d) and d<0 else 0))
    return p[0],p[1],r[i,j],r[S,S]
def study(n,a,box=64):
    print("==",n)
    for k,t in ((0,"A (control)"),(3,"D")):
        f,d=maps(a,k); h,w=a.shape[:2]
        for c,cn in ((3,"brightness"),(0,"red"),(1,"green"),(2,"blue")): print(f"{t} whole {cn}: down %.2f right %.2f likeness %.3f, unmoved %.3f"%peak(corr(f[...,c],d[...,c],(0,h,0,w))))
        R=[]
        for y in range(0,h-box//2,box):
            L=[]
            for x in range(0,w-box//2,box): q=peak(corr(f[...,3],d[...,3],(y,min(y+box,h),x,min(x+box,w)))); L.append("%5.1f %5.1f (%.2f/%.2f)"%q); R.append((y+box/2-h/2,x+box/2-w/2,*q))
            print("   "," | ".join(L))
        R=np.array(R); g=R[:,4]>.35
        for _ in range(4):
            X=np.c_[np.ones(g.sum()),R[g,:2]]; W=np.linalg.lstsq(X,R[g,2:4],rcond=None)[0]; e=np.hypot(*(R[:,2:4]-np.c_[np.ones(len(R)),R[:,:2]]@W).T); g=(R[:,4]>.35)&(e<max(2,2.5*np.median(e[g])))
        print("  straight-line fit: middle %.2f %.2f; per 100 rows %.2f %.2f; per 100 columns %.2f %.2f; blocks used %d of %d; left over %.2f"%(*W[0],*(100*W[1]),*(100*W[2]),g.sum(),len(g),np.median(e[g])),flush=True)
if __name__=="__main__":
    print("shift = where the thing lies in the first picture, less where it lies in the second; full pixels; down, right (likeness there / unmoved)")
    for k in BOX: study(k,get(k))
    for k in ("HARVEST bottom","LOCK","RAPID"): study("ordinary: "+k,PLAIN[k])
