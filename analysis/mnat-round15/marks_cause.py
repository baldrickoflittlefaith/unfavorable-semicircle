"""What acts on whole lines of marks in BELT and RATE?   PY -B analysis/mnat-round15/marks_cause.py WORK > analysis/mnat-round15/marks_cause.txt    (CHECKS.txt, 3, exploratory)"""
import sys,numpy as np; src=open("analysis/mnat-round15/marks_rival.py").read().split("S={n:")[0]; exec(src)
def chi(x,y,B): h=np.histogram2d(x,y,bins=(K,B),range=((-.5,K-.5),(-.5,B-.5)))[0]; h=h[h.sum(1)>0][:,h.sum(0)>0]; e=h.sum(1)[:,None]*h.sum(0)/h.sum(); return ((h-e)**2/e).sum()/((h.shape[0]-1)*(h.shape[1]-1))
cen0=None
for n in("brother","rate","belt"):
    y=np.load(f"{W}/{n}.y.npy",mmap_mode="r"); s=np.asarray(y[:,37:50,:30],np.float32)/64; i,c=cells(s); cen,a,d=sort(c,cen0); cen0=cen if cen0 is None else cen0; bars=(np.asarray(y[i][:,:38,:],np.float32)/64>127).sum(1); on=s[i][:,2:4]>60; wd=30-np.argmax(on.any(1)[:,::-1],1)
    ground=(np.asarray(y[i][:,37:50,34:48],np.float32)/64).mean((1,2)); gq=np.digitize(ground,np.quantile(ground,[.2,.4,.6,.8])); sh=d.mean(1); sq=np.digitize(sh,np.quantile(sh,[.2,.4,.6,.8]))
    f=lambda z,B:np.array([chi(a[:,p],z,B) for p in range(10)]); L=[(f(np.minimum(bars[:,k]//4,9),10),f"bar {k+1}") for k in range(50) if bars[:,k].std()>0]; L+=[(f(i*20//(i.max()+1),20),"time in 20 parts"),(f(wd-18,3),"width of the line"),(f(gq,5),"brightness of the ground"),(f(sq,5),"distance of cells from groups"),(f(i%2,2),"even or odd set")]
    o=sorted(L,key=lambda q:-q[0].mean()); print(f"\n{n}, {len(a)} lines; link of the ten cells with (1 = none), mean and by cell:"); [print(f"   {t:30s} {v.mean():7.2f} | "+" ".join(f"{x:.1f}" for x in v)) for v,t in o[:9]]
    r=[chi(a[:,p],rng.permutation(np.minimum(bars[:,2]//4,9)),10) for p in range(10)]; print(f"   (bar 3 in random order {np.mean(r):.2f})")
    for t,z in(("bar 3",np.minimum(bars[:,2]//4,9)),("width",wd),("distance",sq)):
        g=[links(a[z==k]) for k in np.unique(z) if (z==k).sum()>3000]; print(f"   links inside groups equal in {t}: {g}")
    m=a[:,1:9]; same=np.array([(m[:,:,None]==m[:,None,:]).sum((1,2))])[0]; print("   equal cells within a line, pairs per line",round(float((same.mean()-8)/2),3),"; shuffled",round(float(np.mean([((lambda q:(q[:,:,None]==q[:,None,:]).sum((1,2)).mean())(np.stack([rng.permutation(m[:,p]) for p in range(8)],1))-8)/2 for _ in range(3)])),3)); print("   share of the 35 groups:",(np.bincount(m.ravel(),minlength=K)/m.size).round(3).tolist(),flush=True)
