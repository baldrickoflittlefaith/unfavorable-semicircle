"""Test 2: other pixel orders for the videos that have no known width. Marks in CHECKS.txt.   $P $R/t2_orders.py list|real|made > $R/t2_*.txt
The functions white, pairs, nb, D, SP and HB are read from analysis/hunt/creator/orders.py and not changed."""
import sys,re,math,csv,numpy as np
src=open("analysis/hunt/creator/orders.py").read(); exec(src[src.index("def white"):src.index("for n,a in Q.items")]); C="viewer/composites/"; rd=lambda p:np.fromfile(C+p+".rgb",np.uint8).reshape(-1,3).astype(float); NULL=200
def series():
    S={n:rd("one-offs/"+n) for n in "fold lanyard lone wingset retio love recover upright per quot crem crimp redloc delock 574016 ddr-done".split()}
    for s in (1,2,3,6,8,10,11,12,13,14,18,19,20,21,22,24): S[f"season {s}"]=rd(f"clips/season-{s}")
    z=np.load("analysis/blends/data/clips-April.npz"); C2=dict(zip([q[1:] for q in z["stem"]],z["whole"])); T=re.findall(r"\| Twitter\s+\| (\S+ \S+)\s+\| \S*?(\d+)\s+\| \d+",open("sources/community-wiki/docs/April_10_twitter_series.md",encoding="utf-8").read().replace("04:3 0:44","04:30:44"))
    seen={}; [seen.setdefault(n,t) for t,n in T]; o=sorted((t,n) for n,t in seen.items()); S["10 April, by time"]=np.array([C2[n] for t,n in o if n in C2])
    S["ria (width 25 likely)"]=rd("clips/ria"); return S
def speed(x,fps=30):
    "analysis/frame-speed/speeds.py, unchanged rule; -> speed, share broken, changes, places kept"
    d=np.abs(np.diff(x,axis=0)).max(1)>6; k=np.arange(len(x))
    if d.sum()>20:
        for f in np.arange(.5,fps,.5):
            c=[((d&(np.diff(np.floor(k*f/fps+p).astype(int))==0)).sum(),p) for p in np.arange(0,1,1/60)]; w,p=min(c); w=w/d.sum()/(1-f/fps)
            if w<.1: return f,w,int(d.sum()),np.r_[True,np.diff(np.floor(k*f/fps+p).astype(int))>0]
    return fps,1,int(d.sum()),np.ones(len(x),bool)
_P={}
def orders(N):
    if N in _P: return _P[N]
    L=[]
    for w in range(9,min(N//3,1200)):
        L+=[(f"rows {w}",)+pairs("raster",N,w),(f"serpentine {w}",)+pairs("serp",N,w)]
    s=math.isqrt(N)
    for w in sorted({s-1,s,s+1}):
        if 6<w<=400: L+=[(f"diagonal {w}",)+D(w,N),(f"zigzag {w}",)+D(w,N,True),(f"spiral-in {w}",)+SP(w,N),(f"spiral-out {w}",)+SP(w,N,True)]
    h=1
    while h*h<N: h*=2
    if h<=256: L.append((f"hilbert {h}",)+HB(h,N))
    if h//2>4: L.append((f"hilbert {h//2}",)+HB(h//2,N))
    L=[q for q in L if len(q[1])>=20]
    if N>20000: _P.clear(); return L
    n=np.array([len(q[1]) for q in L]); _P.clear(); _P[N]=([q[0] for q in L],np.concatenate([q[1] for q in L]).astype(np.int32),np.concatenate([q[2] for q in L]).astype(np.int32),np.r_[0,np.cumsum(n)],n); return _P[N]
def score(y,O):
    names,i,j,c,n=O; p=y[i]*y[j]; return np.add.reduceat(p,c[:-1])/np.sqrt(n)
def test(a,rng,null=NULL):
    y=white(a); O=orders(len(a)); z=score(y,O); b=int(np.argmax(z)); names,i,j,c,n=O; s=slice(c[b],c[b+1]); p=y[i[s]]*y[j[s]]; h=[p[(i[s]%2)==k].sum()/math.sqrt(max((i[s]%2==k).sum(),1)) for k in(0,1)]
    m=[]; K=27; q=[a[k:k+K] for k in range(0,len(a),K)]
    for _ in range(null): m.append(score(white(np.concatenate([q[k] for k in rng.permutation(len(q))])),O).max())
    m=np.array(m); o=int(np.argmax(np.where([r.startswith("rows") for r in names],-9,z))); return z[b],names[b],h,m,z[o],names[o],len(names)
def show(n,a,rng,note=""):
    z,l,h,m,z2,l2,t=test(a,rng); ok=bool(z>m.max() and min(h)>3 and z>4.7); print(f"{n:26s} {len(a):6d} pixels | best {z:5.1f} {l:16s} halves {h[0]:.1f} {h[1]:.1f} | best of each shuffled copy: middle {np.median(m):.1f}, 95% {np.quantile(m,.95):.1f}, highest {m.max():.1f} | best other than rows {z2:.1f} {l2} | {'PASSES' if ok else 'no'} {note}",flush=True); return ok,l,t
def lay(im,order):
    "writes a square picture out in the given order"
    w=len(im); f=im.reshape(-1,3); g=np.arange(w*w).reshape(w,w)
    if order=="rows": return f
    if order=="serpentine": g=g.copy(); g[1::2]=g[1::2,::-1]; return f[g.ravel()]
    if order in("diagonal","zigzag"): return np.array([im[r,s-r] for s in range(2*w-1) for r in (range(max(0,s-w+1),min(w,s+1)) if not(order=="zigzag" and s%2) else reversed(range(max(0,s-w+1),min(w,s+1))))])
    if order.startswith("spiral"):
        o=[]
        while g.size: o+=list(g[0]); g=np.rot90(g[1:])
        return f[np.array(o)[::-1 if order=="spiral-out" else 1]]
    h=1
    while h<w: h*=2
    def d2xy(N,d):
        t=d;x=y=0;s=1
        while s<N:
            rx=1&(t//2);ry=1&(t^rx)
            if ry==0:
                if rx==1:x=s-1-x;y=s-1-y
                x,y=y,x
            x+=s*rx;y+=s*ry;t//=4;s*=2
        return y,x
    return np.array([im[p] for p in (d2xy(h,d) for d in range(h*h)) if p[0]<w and p[1]<w])
if __name__=="__main__":
    mode=sys.argv[1]; rng=np.random.default_rng(1); S=series()
    if mode=="list":
        print("name\tpixels as saved\tcolours\tchanges over 6 levels\tspeed found\tbroken\tpixels left\tin the test"); 
        for n,a in S.items(): f,b,c,k=speed(a,15 if n=="lanyard" else 12 if n=="quot" else 25 if n=="ddr-done" else 30); u=len(np.unique(a.round(),axis=0)); print(n,len(a),u,c,f if "season" not in n and "April" not in n and "ria" not in n else "one clip a pixel",f"{b:.3f}",k.sum(),"yes" if u>5 and len(a)>=60 else "no: too few colours or pixels",sep="\t")
        print("strand, rows 249 to 498 at 599 wide\t149750\t-\t-\t25 (removed before)\t-\t149750\tyes\nLEFT OUT, constant or under 6 colours: sqen, resqen, holdout, max-tend, reset strange yd, zufcho, nameless, limit, brill b, or (4). LEFT OUT, no picture: hull (film), diagonal, stem, cullet, fend, locus, breadth, slim, dual (faces); neo, azo, diff (text).")
    if mode=="real":
        t=0; hit=[]
        for n,a in S.items():
            if len(np.unique(a.round(),axis=0))<=5 or len(a)<60: continue
            ok,l,k=show(n,a,rng,"as saved"); t+=k; hit+=[n+" as saved: "+l]*ok
            if "season" in n or "April" in n or "ria" in n: continue
            f,b,c,k=speed(a,15 if n=="lanyard" else 12 if n=="quot" else 25 if n=="ddr-done" else 30)
            if not k.all(): ok,l,q=show(n,a[k],rng,f"repeats out, {f} a second, {c} changes"+(": speed not trusted" if c<40 else "")); t+=q; hit+=[n+" repeats out: "+l]*ok
        z=np.load("analysis/shared-sources/set.npz"); B=z["BRING"].reshape(-1,3); a=z["STRAND"][249:].reshape(-1,3).astype(float); NULL=20
        for nm,q in (("bring, shown pixels",B[B[:,0]>=0].astype(float)),): ok,l,k=show(nm,q,rng,"known row 73.5"); t+=k; hit+=[nm+": "+l]*ok
        for part in range(5): ok,l,k=show(f"strand lower, fifth {part+1}",a[part*29950:(part+1)*29950][:19999],rng,"19,999 pixels, 20 copies"); t+=k; hit+=[f"strand lower {part+1}: "+l]*ok
        print("orders tried",t,"| old luck limit",round(math.sqrt(2*math.log(t)),1),"| passes:",hit)
    if mode=="made":
        z=np.load("analysis/shared-sources/set.npz"); names="LOCK BRILL BROTHER BROAD PORT RUN CFO GEN NODE LOYAL DEPTH FORM".split(); NULL=40; T={}
        for w in (17,32,50,77):
            for rep in (0,1):
                for order in "rows serpentine diagonal zigzag spiral-in spiral-out hilbert".split():
                    for k in range(12):
                        im=z[names[k]].astype(float); r=np.random.default_rng([w,k]); H,V=im.shape[:2]
                        for _ in range(200):
                            y,x=r.integers(0,H-w+1),r.integers(0,V-w+1); c=im[y:y+w,x:x+w]
                            if (c<0).mean()<.02 and c.std()>12: break
                        a=lay(np.maximum(c,0),order); a=a if not rep else a[np.floor(np.arange(int(len(a)*1.2))*25/30).astype(int)]; q=test(a,rng,NULL); ok=q[0]>q[3].max() and min(q[2])>3 and q[0]>4.7
                        right=q[1].split()[0]==order; T.setdefault((w,rep,order),[]).append((ok,ok and right)); 
                    v=T[w,rep,order]; print(f"OURS {w} x {w}, {order:10s} {'one in five repeated' if rep else 'one colour a pixel  '}: passes {sum(x[0] for x in v)}, with the right kind of order {sum(x[1] for x in v)} of {len(v)}",flush=True)
