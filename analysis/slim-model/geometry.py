"""Test 4: the form of the solid in numbers, against other models.   usage: geometry.py COLLECTION.pkl|none"""
import sys,pickle; sys.path.insert(0,"analysis/slim-model"); from lib import *; from eye import U,box,squares
@njit(cache=True)
def back(G,X,c,n,o):
    h=0
    for i in range(len(X)):
        d=(X[i,0]-c[0])*n[0]+(X[i,1]-c[1])*n[1]+(X[i,2]-c[2])*n[2]-o; a=int(np.floor(X[i,0]-2*d*n[0]+.5)); b=int(np.floor(X[i,1]-2*d*n[1]+.5)); e=int(np.floor(X[i,2]-2*d*n[2]+.5))
        if 0<=a<G.shape[0] and 0<=b<G.shape[1] and 0<=e<G.shape[2]: h+=G[a,b,e]
    return h
@njit(cache=True,parallel=True)
def planes(G,X,c,N):
    v=np.zeros(len(N)); w=np.zeros(len(N))
    for i in prange(len(N)):
        for k in range(-12,13):
            h=back(G,X,c,N[i],k*.5); s=h/(2*len(X)-h)
            if s>v[i]: v[i]=s; w[i]=k*.5
    return v,w
k=np.arange(4000)+.5; q=np.arccos(1-2*k/4000); t=np.pi*(1+5**.5)*k; N2=np.stack([np.cos(t)*np.sin(q),np.sin(t)*np.sin(q),np.cos(q)],1); N2=N2[N2[:,2]>0]     # 2,000 directions, half of the sphere
def mirror(I): G=box(I); X=(I-I.min(0)+2).astype(float); v,w=planes(G,X,X.mean(0),N2); i=int(np.argmax(v)); a=planes(G,X,X.mean(0),np.eye(3))[0]; return v,i,w[i],a
def hollow(I):
    G=box(I)>0; h=np.ones(G.shape,bool)
    for a in range(3): h&=np.maximum.accumulate(G,a)&np.flip(np.maximum.accumulate(np.flip(G,a),a),a)
    return (h&~G).sum()/len(I)
def euler(I):
    "tunnels of the solid made of closed unit boxes round the points (points touching at a corner are joined)"
    G=box(I).astype(bool); s=G.shape; n=[0]*4
    for m in itertools.product((0,1),repeat=3):          # m: directions in which the piece has no thickness
        P=np.zeros([a+b for a,b in zip(s,m)],bool)
        for o in itertools.product(*[(0,1) if b else (0,) for b in m]): P[tuple(slice(a,a+z) for a,z in zip(o,s))]|=G
        n[3-sum(m)]+=int(P.sum())
    x=n[0]-n[1]+n[2]-n[3]; c=ND.label(~np.pad(G,1))[1]-1; p=ND.label(G,np.ones((3,3,3)))[1]; return p+c-x,c
def flat(I):
    "largest patch of joined squares in one plane"
    G=box(I).astype(int); b=0
    for a in range(3):
        d=np.moveaxis(np.diff(G,axis=a),a,0)
        for z in d:
            for s in (1,-1): l,m=ND.label(z==s); b=max(b,int(np.bincount(l.ravel())[1:].max()) if m else 0)
    return b
def centres(I):
    "middle of every square, in the grid's own numbers"
    G=box(I).astype(int); o=I.min(0)-2; return np.concatenate([np.argwhere(np.diff(G,axis=a)!=0)+np.eye(3)[a]*.5+o for a in range(3)])
def slope(I):
    "largest flat patch at any slope: squares within 0.6 box of a plane, joined by neighbourhood (2 boxes), whose smoothed normal lies within 20 degrees of the plane's; share of all squares"
    G=np.pad(box(I),2).astype(float); B=ND.gaussian_filter(G,1.2); g=np.stack(np.gradient(B),-1); P=centres(I); p=np.rint(P-I.min(0)+4).astype(int); n=-g[tuple(p.T)]; n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; best=0
    for u in np.r_[N2[::4],-N2[::4]]:
        k=n@u>.94
        if k.sum()<=best: continue
        d=P[k]@u; f=np.floor(d/.4).astype(int); f-=f.min(); c=np.bincount(f,minlength=3); r=np.convolve(c,[1,1,1],"same"); j=int(np.argmax(r))
        if r[j]<=best: continue
        s=P[k][np.abs(f-j)<=1]; M=np.zeros(np.ptp(s,axis=0).astype(int)+3,bool); M[tuple((s-s.min(0)).astype(int).T)]=1; l,_=ND.label(M,np.ones((3,3,3))); best=max(best,int(np.bincount(l[tuple((s-s.min(0)).astype(int).T)]).max()))
    return best/len(P)
def measures(I): v,i,w,a=mirror(I); return dict(mirror=float(v[i]),axis_mirror=float(a.max()),hollow=float(hollow(I)),squares=squares(I)/len(I)**(2/3),tunnels=euler(I)[0],flat=flat(I)/squares(I),slope=slope(I))
def fit(P,sphere):
    "least squares: centre, half axes and turn; residual = distance along the ray from the centre"
    from scipy.optimize import least_squares
    c=P.mean(0); w,E=np.linalg.eigh(np.cov((P-c).T)); r=np.sqrt(w*3)
    if sphere: f=lambda x:np.linalg.norm(P-x[:3],axis=1)-x[3]; x=least_squares(f,np.r_[c,r.mean()],loss="soft_l1",f_scale=.7).x; return x[:3],np.repeat(x[3],3),np.eye(3),f(x)
    if np.linalg.det(E)<0: E[:,0]*=-1
    def f(x): y=(P-x[:3])@Rotation.from_rotvec(x[6:]).as_matrix(); L=np.linalg.norm(y,axis=1); return L-L/np.maximum(np.linalg.norm(y/np.abs(x[3:6]),axis=1),1e-6)
    x=least_squares(f,np.r_[c,r,Rotation.from_matrix(E).as_rotvec()],loss="soft_l1",f_scale=.7).x; return x[:3],np.abs(x[3:6]),Rotation.from_rotvec(x[6:]).as_matrix(),f(x)
def cover(P,c,ax,R): y=(P-c)@R/ax; y/=np.linalg.norm(y,axis=1)[:,None]; return float(((U@y.T).max(1)>np.cos(np.radians(11))).mean())
def lumps(I,say=True):
    G=np.pad(box(I),4).astype(bool); o=I.min(0)-6; d=ND.distance_transform_edt(G); core=d>2; near=ND.distance_transform_edt(~core)<=2.01; op=near&G; l,k=ND.label(core,np.ones((3,3,3))); s=np.bincount(l.ravel())[1:]; out=[]; idx=ND.distance_transform_edt(~core,return_indices=True)[1]; own=l[tuple(idx)]*op; C=centres(I)-o
    if say: print("points left after opening with a ball of radius 2: %d of %d, in %d lumps"%(op.sum(),len(I),k))
    fl,ce=np.floor(C).astype(int),np.ceil(C).astype(int); side=np.maximum(own[tuple(fl.T)],own[tuple(ce.T)])
    for j in np.argsort(-s):
        P=C[side==j+1]; m=int((own==j+1).sum())
        if m<60: continue
        z=[]
        for sp in (True,False): c,ax,R,e=fit(P,sp); ok=np.abs(e)<1; z.append((c+o,ax,np.sqrt((e**2).mean()),np.median(np.abs(e)),cover(P[ok],c,ax,R)))
        out.append((m,z))
        if say:
            for nm,(c,ax,r,md,cv) in zip(("sphere   ","ellipsoid"),z): print("   lump of %4d points, %s centre %s half axes %s | residual rms %.2f, middle %.2f boxes | squares within 1 box cover %.2f of the directions"%(m,nm,c.round(1),np.sort(ax).round(1),r,md,cv))
    return out
if __name__=="__main__":
    I=slim(); s=measures(I); v,i,w,a=mirror(I); print("SLIM: points",len(I),"squares",squares(I),"tunnels and closed holes",euler(I),"largest flat patch along the axes",flat(I),"squares")
    print("mirror planes, 2,000 directions: best %.3f at normal %s, offset %.1f; median %.3f, 95%% %.3f; along the grid axes %s"%(v[i],N2[i].round(2),w,*np.quantile(v,[.5,.95]),a.round(3))); print("lumps:"); lumps(I)
    print("PLANTED BY US, ball of radius 4.6 and ellipsoid 4 x 5 x 6.5 on the grid:"); g=np.stack(np.meshgrid(*[np.arange(-9,10)]*3,indexing="ij"),-1).reshape(-1,3); lumps(g[np.linalg.norm(g+.2,axis=1)<4.6]); lumps(g[np.linalg.norm((g+.2)/[4,5,6.5],axis=1)<1])
    if sys.argv[1]=="none": sys.exit()
    S=pickle.load(open(sys.argv[1],"rb")); by={}; [by.setdefault(m["name"],{}).setdefault(m["fill"],m) for m in S]; names=sorted(k for k in by if "parity" in by[k]); rng=np.random.default_rng(3); rows=[]
    for k in rng.permutation(len(names)):
        r=[]
        for f in ("parity","full"):
            m=by[names[k]].get(f); sv=(2711/m["vol"])**(1/3)*m["n"] if m else 99
            if sv>45: break
            G=grid(m); h=np.stack(np.meshgrid(*[np.arange(-25,26)]*3,indexing="ij"),-1).reshape(-1,3); j=np.floor(h/sv*m["n"]+(m["N"]-1)/2+.5).astype(int); ok=((j>=0)&(j<m["N"])).all(1); h,j=h[ok],j[ok]; r.append(measures(h[G[tuple(j.T)]>0]))
        if len(r)==2: rows.append(r)
        if len(rows)==200: break
    print("\n200 other models brought to the same number of points. SLIM; then median, 5%, 95% and share of models below SLIM, for parity fill (overlaps hollow) and for full fill")
    for q,l in (("mirror","best mirror plane"),("axis_mirror","best mirror plane along the grid"),("hollow","enclosed outside points / inside points"),("squares","squares / points^(2/3)"),("tunnels","tunnels"),("flat","largest flat patch along the grid, share"),("slope","largest flat patch at any slope, share")):
        print("  %-42s SLIM %8.3f"%(l,s[q]),*[" | %s %.3f (%.3f to %.3f), below SLIM %.1f%%"%(n,*np.quantile(x,[.5,.05,.95]),100*(x<s[q]).mean()) for n,x in (("parity",np.array([r[0][q] for r in rows])),("full",np.array([r[1][q] for r in rows])))])
