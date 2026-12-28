"""Question 1, added: tint and borders in RAPID's bar.  python -B rapid_borders.py > rapid_borders.txt"""
import numpy as np
rng=np.random.default_rng(3); LS=np.arange(77,601)
R=np.fromfile("viewer/composites/one-offs/rapid.rgb",np.uint8).reshape(-1,3)[1:].reshape(500,500,3)[...,0].astype(int)
def tint(x):
    o=set()
    for c in range(len(x)-14):
        t=x[c:c+15].reshape(5,3)
        if np.ptp(t,axis=0).max()<=3 and t[:,0].min()-t[:,1:].max()>=10 and abs(t[:,1]-t[:,2]).max()<=3: o.add(c%3)
    return sorted(o)
def borders(x,start):
    w=x>=250; o=[]
    for c in range(6,len(x)-5):
        if w[c-6:c].all() and not w[c:c+6].any(): o.append((start+c,0))
        if w[c:c+6].all() and not w[c-6:c].any(): o.append((start+c,1))
    return o
def score(B):
    "B: (row, place in the run, kind)"
    p=[(a[1]-b[1]) for i,a in enumerate(B) for b in B[:i] if a[2]==b[2] and a[0]-b[0]>=2]; p=np.array(p); 
    if len(p)==0: return np.zeros(len(LS)),0
    m=p[:,None]%LS; near=(np.minimum(m,LS-m)<=2).sum(0); e=len(p)*5/LS; return (near-e)/np.sqrt(e*(1-5/LS)+.25),near
if __name__=="__main__":
    f=[]; print("tint: row, columns modulo 3 of the high number; (1 - row) modulo 3")
    for r in range(23):
        t=tint(R[r,:76]); 
        if t: print("  row %d: %s; %d"%(r,t,(1-r)%3)); f.append(t==[(1-r)%3])
    print("  rows that fit: %d of %d; chance %.5f"%(sum(f),len(f),3.**-(len(f)-1)))
    f=[(r,tint(R[r,:76])) for r in range(23,420)]; f=[(r,t[0]) for r,t in f if len(t)==1]; print("  rows 23 to 419 with one phase: %d; best shares for a phase falling by 0, 1, 2 a row, in stretches of 23 rows:"%len(f))
    for a in range(23,420,23):
        q=[(r,t) for r,t in f if a<=r<a+23]
        if len(q)>=4: print("    rows %d to %d: %d rows:"%(a,a+22,len(q)),[max(sum((p0-k*r)%3==t for r,t in q) for p0 in range(3)) for k in range(3)])
    rows=[borders(R[r,:76],0) for r in range(23)]; B=[(r,55*r+c,k) for r in range(23) for c,k in rows[r]]; print("borders (row, place, L or R):",[(r,int(p),"LR"[k]) for r,p,k in B])
    z,n=score(B); o=np.argsort(-z,kind="stable"); luck=[]
    for _ in range(2000): s=rng.integers(0,6000,23); luck.append(score([(r,s[r]+c,k) for r in range(23) for c,k in rows[r]])[0].max())
    print("best L:",[(int(LS[i]),round(float(z[i]),1),int(n[i])) for i in o[:16]]); print("luck 99%% %.1f"%np.quantile(luck,.99)); print("L of interest:",{L:(round(float(z[L-77]),1),int(n[L-77])) for L in (111,144,147,148,150,222,444,445)})
    out={}
    for w in (74,111,148,200):
        c={"right":0,"part or multiple":0,"wrong":0,"nothing above luck":0}
        for _ in range(15):
            H=40; a=np.full((H*2,w,3),254); nc=int(rng.integers(2,5)); pitch=w/nc
            for _ in range(int(rng.integers(6,15))):
                x0=int(rng.integers(nc)*pitch+pitch*.2); x1=int(x0+rng.choice([.25,.5,.65])*pitch); y0=int(rng.integers(H)); y1=y0+int(rng.integers(2,7)); a[y0:y1,x0:x1]=[220-int(rng.integers(60))]*3+np.array([0,-33,-33])
            x=a.ravel(); st=int(rng.integers(3*w)); rw=[borders(x[st+r*(3*w+55):][:76],0) for r in range(23)]; b=[(r,55*r+c_,k) for r in range(23) for c_,k in rw[r]]
            if len(b)<4: c["nothing above luck"]+=1; continue
            zz,_n=score(b); L=int(LS[zz.argmax()]); lk=np.quantile([score([(r,s[r]+c_,k) for r in range(23) for c_,k in rw[r]])[0].max() for s in rng.integers(0,6000,(200,23))],.99)
            c["nothing above luck" if zz.max()<=lk else "right" if L==3*w else "part or multiple" if any(abs(3*w-k*L)<=k for k in range(1,5)) or L%(3*w)==0 else "wrong"]+=1
        print("made pictures",w,"wide:",c)
