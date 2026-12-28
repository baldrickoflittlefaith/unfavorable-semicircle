"Step 2: is a pixel foretold by the row above?   python -B analysis/fond-rows/predict.py PICS.npz posted   (then again with: past)"
import sys; from base import *; from sklearn.ensemble import ExtraTreesRegressor as ET
F,m,n,h,B=load(sys.argv[1]); dim=m<=40; own=~B&~dim; H,W=m.shape; R=np.random.default_rng(1)
def fill(F,n,o):   # each stray in a lines' column takes the last own pixel over it
    F,n,o=F.copy(),n.copy(),o.copy()
    for y in range(1,H):
        s=B[y]&~A&o[y-1]; F[y,s],n[y,s],o[y,s]=F[y-1,s],n[y-1,s],True
    return F,n,o
def feats(F,n,dys,dxs,slide=0,keep=0):
    out=[]
    for dy,dx in zip(dys,dxs):
        s=0 if dx==keep else slide; Y=np.clip(np.arange(H)+dy,0,H-1); X=(np.arange(W)+dx+s)%W
        out+= [F[Y][:,X]/255,n[Y][:,X]]
    return np.concatenate(out,2)
WIN={"1 wide":[0],"3 wide":[-1,0,1],"5 wide":[-2,-1,0,1,2],"7 wide":[-3,-2,-1,0,1,2,3],"2 apart":[-2,0,2]}
def score(X,prev,po,ok,tag):
    d=np.abs(n-prev).max(2); base=own&po&ok; ch=base&(d>.15); st=base&(d<=.10); r=[]
    yy,xx=np.where(own&ok); fold={"rows":(yy//5)%5,"cols":(xx//20)%5}; x,t=X[yy,xx],n[yy,xx]
    for k in ("rows","cols"):
        p=np.zeros_like(t)
        for i in range(5):
            a=fold[k]==i; p[a]=ET(80,min_samples_leaf=2,max_features=.5,random_state=i,n_jobs=1).fit(x[~a],t[~a]).predict(x[a])
        hit=np.abs(p-t).max(1)<=.10; r+=[hit[ch[yy,xx]].mean(),hit[st[yy,xx]].mean()]
    print("  %-34s changed %5d | unseen rows: changed %.3f steady %.3f | unseen columns: changed %.3f steady %.3f"%(tag,ch.sum(),*r),flush=True)
yy,xx=np.mgrid[:H,:W]
def run(F1,n1,o1,F2,n2,o2,lab,full):
    print(lab); up=np.roll(n1,1,0),np.roll(o1,1,0); dn=np.roll(n2,-1,0),np.roll(o2,-1,0)
    for w,dx in WIN.items():
        if full or w in("7 wide",): score(feats(F1,n1,[-1]*len(dx),dx),*up,yy>0,"from above, "+w)
    dx=WIN["7 wide"]; score(feats(F2,n2,[1]*7,dx),*dn,yy<H-1,"from below, 7 wide")
    for s in range(20,200,20): score(feats(F1,n1,[-1]*7,dx,s),*up,yy>0,"above, neighbours slid %d"%s)
t0=(F,n,own); fu=fill(*t0); fd=tuple(a[::-1] for a in t0)
Br=B; B=B[::-1]; fd=tuple(a[::-1] for a in fill(*fd)); B=Br
P=sys.argv[2]
if P=="posted": run(*t0,*t0,"AS POSTED",True)
if P=="posted":
  for s,nm in ((-1,"left"),(1,"right")): score(feats(F,n,[-3,-2,-1,0,1,2,3],[2*s]*7),np.roll(n,-2*s,1),np.roll(own,-2*s,1),(xx+2*s>=0)&(xx+2*s<W),"from the %s, 2 columns away, 7 tall"%nm)
if P=="past": run(*fu,*fd,"SEEING PAST STRAYS",True)
if P=="posted": sys.exit()
print("BANDS: hue of the row (median of all bands' columns), unseen rows, from the hue of the row above or below")
b=np.median(n[:,A],1)
for nm,a,c in (("from above",b[:-1],b[1:]),("from below",b[1:],b[:-1])):
    f=np.arange(len(a))//5%5; e=[]
    for i in range(5):
        q=ET(300,min_samples_leaf=2,random_state=i).fit(a[f!=i],c[f!=i]).predict(a[f==i]); e+=list(np.abs(q-c[f==i]).max(1))
    print("  %s: median error %.3f, same as neighbour %.3f"%(nm,np.median(e),np.median(np.abs(a-c).max(1))))
g=[np.median(n[own[:,x],x],0) if own[:,x].sum()>9 else np.full(3,np.nan) for x in range(W)]; k=t=0
for y in range(1,H-1):
    for x in range(2,W-2):
        if B[y,x] and not A[x] and own[y-1,x] and own[y+1,x]:
            o=[z for z in (-2,-1,1,2) if own[y-1,x+z]]
            if all(np.abs(n[y-1,x]-n[y-1,x+z]).max()>.3 for z in o): t+=1; k+=np.abs(n[y-1,x]-n[y+1,x]).max()<=.10
print("MEMORY: strays with no pixel of the column's hue near it in the row above: %d; the hue comes back under the stray in %.3f"%(t,k/t))
