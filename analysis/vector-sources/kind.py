"""STEP 1 and 2. From the project folder:  PYTHON kind.py WORK SO      Reads WORK/lib for the control drawings; writes WORK/masks.npz and prints step 1."""
import sys, os; W,so=sys.argv[1:3]; os.environ["OUTLINE_SO"]=so; H="analysis/vector-sources"; sys.path[:0]=[H,"analysis/dual-raw","analysis/shape-views"]; os.makedirs(W+"/pic",exist_ok=True)
import io, contextlib, numpy as np; from scipy import ndimage as nd; from scipy.spatial import cKDTree
import svg; from control import extrude, pick
src=open("analysis/dual-raw/pieces.py").read(); a=sys.argv; sys.argv=["x","raw",W+"/pic"]; g={}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src,"pieces.py","exec"),g)       # the 18 pieces of dual-raw, made again by its own script; its pictures go to WORK
sys.argv=a; K,C=g["raw"].K,g["raw"].C; M,off,top=g["M"],g["off"],g["top"]; U=g["U"]; disc=g["disc"]
def maps(U): g["cx"]=(U[:,0]*K[0]+C[0]).round().astype(int)+off; g["cy"]=top-(U[:,1]*K[1]+C[1]).round().astype(int); f=g["near_map"](U[:,2]); b=256-g["near_map"](256-U[:,2]); return f,b,~np.isnan(f)&~np.isnan(b)
def normals(X,at,R):
    T=cKDTree(X); N=[]; I=[]
    for s in range(0,len(at),1000):
        for j,i in enumerate(T.query_ball_point(X[at[s:s+1000]],R)):
            if len(i)<25: continue
            q=X[i]-X[i].mean(0); w,e=np.linalg.eigh(q.T@q/len(i))
            if w[0]<.25*w[1]: N.append(e[:,0]); I.append(at[s+j])
    return np.abs(np.array(N).reshape(-1,3)),np.array(I,int)
s15=np.sin(np.radians(15)); c15=np.cos(np.radians(15)); lean=lambda n:np.degrees(np.arcsin(np.clip(n[:,2],0,1)))
def measure(U,pieces,own):
    """share side-on and facing at three patch sizes; lean of the outer wall; lean of each piece's free rim; range of each own back"""
    V=U+np.random.default_rng(0).uniform(-.5,.5,U.shape); r=np.random.default_rng(1).choice(len(V),20000,replace=False); full=256/np.ptp(U,axis=0).max(); side=[];face=[]
    for R in (7,9,12): n,_=normals(V,r,R/full); side.append((n[:,2]<s15).mean()); face.append((n[:,2]>c15).mean())
    f,b,ok=maps(U); cx,cy=g["cx"],g["cy"]; o=nd.binary_fill_holes(ok); d=nd.distance_transform_edt(o)/1.22; fz=np.where(ok,f,999); z=U[:,2]
    q=np.nonzero(d[cy,cx]<=3)[0]; q=np.random.default_rng(2).permutation(q)[:6000]; n,_=normals(V,q,7/full); outer=lean(n); P=[]; B=[]
    for m in pieces:
        e=nd.binary_erosion(m,disc(2)); e=e if e.sum()>30 else m; F0=np.median(f[e]); B0=np.percentile(b[e&ok],[10,50,90]); B.append((F0,B0[1],B0[2]-B0[0]))
        beyond=nd.binary_dilation(m,disc(5))&~nd.binary_dilation(m,disc(2)); far=np.where(ok,f,200.); open_=nd.binary_dilation(beyond&(far>F0+10),disc(4)); rim=(np.abs(nd.distance_transform_edt(m)-nd.distance_transform_edt(~m))<=4)&open_
        lim=min(B0[1],F0+25); q=np.nonzero(rim[cy,cx]&(z>F0+4)&(z<lim-3))[0]
        if len(q)<60: P.append((np.nan,0)); continue
        n,_=normals(V,np.random.default_rng(3).permutation(q)[:1500],7/full); P.append((np.median(lean(n)) if len(n)>30 else np.nan,len(n)))
    return dict(side=np.array(side),face=np.array(face),outer=np.median(outer),P=P,B=B,out=o,f=f,b=b,ok=ok)
def fits(m):
    """stretches of 24 levels: rms distance from a line and from a parabola, and the share that is a line within 0.5"""
    r=[]
    for s in g["rim"](m):
        s=s/1.22; L=np.r_[0,np.cumsum(np.hypot(*np.diff(s,axis=0).T))]; t=np.arange(0,L[-1]-24,6)
        for u in t:
            w=np.linspace(u,u+24,25); q=np.stack([np.interp(w,L,s[:,i]) for i in (0,1)],1); q-=q.mean(0); a=np.linalg.svd(q,full_matrices=False)[2]; q=q@a.T; c1=np.polyfit(q[:,0],q[:,1],1); c2=np.polyfit(q[:,0],q[:,1],2); r.append((np.std(q[:,1]-np.polyval(c1,q[:,0])),np.std(q[:,1]-np.polyval(c2,q[:,0]))))
    r=np.array(r).reshape(-1,2); return r
show=lambda l,m,r:print("%-26s side-on %s facing %s | outer wall leans %4.1f degrees | rims of pieces, middle %4.1f | stretches of 24 levels: line within 0.5: %.2f, curve within 0.5: %.2f, neither: %.2f"%(l," ".join("%.2f"%x for x in m["side"])," ".join("%.2f"%x for x in m["face"]),m["outer"],np.nanmedian([p[0] for p in m["P"]]+[np.nan]),(r[:,0]<.5).mean(),((r[:,0]>=.5)&(r[:,1]<.5)).mean(),(r[:,1]>=.5).mean()),flush=True)
names=list(g["V"]); pieces=[g["V"][n] for n in names]; own={r[0]:r[10]=="yes" for r in g["rows"]}; D=measure(U,pieces,own); show("DUAL",D,fits(D["out"]))
print("  piece | lean of its free rim (patches) | front, back, 10-90% range of the back | own back")
for n,p,b in zip(names,D["P"],D["B"]): print("  %-24s %5.1f (%4d) | %3.0f %3.0f %3.0f | %s"%(n,*p,*b,"yes" if own[n] else "hidden"))
ctl=[]; back=[]
four=pick(W,12,seed=5)
for i,(nm,ps) in enumerate(four):
    X,ms,bk=extrude(ps,seed=100+i); g_=X; f,b,ok=maps(X); vis=[]
    for (m,fr,ba) in ms:      # the control's own pieces: where this piece is the nearest from the front, and from the back
        q=np.zeros((M,M),bool); yy,xx=np.nonzero(m); q[top-np.clip((yy*K[1]+C[1]).round().astype(int),-20,275),(xx*K[0]+C[0]).round().astype(int)+off]=1; q=nd.binary_closing(q,disc(1)); a1=q&ok&(np.abs(np.where(ok,f,999)-fr)<4); a2=a1&(np.abs(np.where(ok,b,999)-ba)<6)
        if a1.sum()>900: vis.append((a1,a2.sum()>.5*a1.sum()))
    m=measure(X,[v[0] for v in vis],None); show("control %d"%i,m,fits(m["out"])); ctl.append(m); back+=[b[2] for v,b in zip(vis,m["B"]) if v[1]]
for l,k in (("noise 2",dict(noise=2.)),("rounded, 3",dict(smooth=3.))):      # beside it, not used for the marks
    for i in range(4): X,_,_=extrude(four[i][1],seed=100+i,**k); m=measure(X,[],None); show("  control %d, %s"%(i,l),m,fits(m["out"]))
lo=np.min([m["side"] for m in ctl],0); hi=np.max([m["side"] for m in ctl],0); mx=max(m["outer"] for m in ctl); rl=[np.nanmedian([p[0] for p in m["P"]]+[np.nan]) for m in ctl]
A=((D["side"]>=lo)&(D["side"]<=hi)).sum()>=2 and D["outer"]<=mx+5; print("a) UPRIGHT: controls side-on %s to %s, outer lean %.1f to %.1f, rims %.1f to %.1f -> %s"%(lo.round(2),hi.round(2),min(m["outer"] for m in ctl),mx,np.nanmin(rl),np.nanmax(rl),"YES" if A else "NO"))
lim=max(6,np.percentile(back,90)); w=[b[2] for n,b in zip(names,D["B"]) if own[n]]; rows={r[0]:r for r in g["rows"]}; w2=[int(rows[n][7]-rows[n][5]) for n in names if own[n]]; print("b) CONSTANT: limit %.1f (controls' own backs: %d, 50%% %.1f 90%% %.1f); DUAL ranges, as in dual-raw %s: %d of %d pass -> %s"%(lim,len(back),np.median(back),np.percentile(back,90),w2,sum(x<=lim for x in w2),len(w2),"YES" if sum(x<=lim for x in w2)>=10 else "NO"))
th=np.array([rows[n][8] for n in names if own[n]]); cnt=lambda t:max((np.abs(t-c)<=3).sum() for c in np.arange(0,90)); rg=np.random.default_rng(0); r=np.array([cnt(rg.uniform(th.min(),th.max(),len(th))) for _ in range(10000)]); p=(r>=cnt(th)).mean(); print("c) SHARED: thicknesses %s: largest group within 3 levels %d, by chance %.1f, p %.3f -> %s"%(sorted(th.tolist()),cnt(th),r.mean(),p,"YES" if p<.05 else "NO"))
y,x=np.mgrid[:M,:M]; e=[(l,fits(m)) for l,m in (("a circle, radius 40",np.hypot(y-150,x-150)<49),("a tilted straight edge",(np.abs((y-150)+.37*(x-150))<60)&(np.abs(x-150)<90)))]
for l,r in e: print("d) error: %-24s rms from a line, middle %.2f; from a curve %.2f"%(l,*np.median(r,0)))
r=fits(D["out"]); print("d) DUAL's outline: rms from a line, middle %.2f; from a curve %.2f"%tuple(np.median(r,0)))
np.savez_compressed(W+"/masks.npz",points=U,dual=D["out"],front=D["f"],back=D["b"],ok=D["ok"],names=np.array(names),pieces=np.array(pieces))
