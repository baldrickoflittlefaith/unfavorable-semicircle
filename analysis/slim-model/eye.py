"""Test 5: is there a ball or half ball inside a hollow sphere?   usage: eye.py COLLECTION.pkl"""
import sys,pickle; sys.path.insert(0,"analysis/slim-model"); from lib import *
i=np.arange(300)+.5; ph=np.arccos(1-2*i/300); th=np.pi*(1+5**.5)*i; U=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1); ST=.25; NRAD=96
def box(I): I=np.asarray(I); G=np.zeros(tuple(np.ptp(I,axis=0)+5),np.uint8); G[tuple((I-I.min(0)+2).T)]=1; return G
@njit(cache=True)
def profile(G,c,U):
    "for every radius: share of directions with a crossing outwards (solid to empty) and inwards (empty to solid) within 0.75 box; a direction counts once"
    m=NRAD; o=np.zeros(m); w=np.zeros(m); a,b,d=G.shape
    for u in range(len(U)):
        last=G[int(c[0]+.5),int(c[1]+.5),int(c[2]+.5)]; lo=-9; li=-9
        for r in range(1,m):
            x=int(np.floor(c[0]+U[u,0]*r*ST+.5)); y=int(np.floor(c[1]+U[u,1]*r*ST+.5)); z=int(np.floor(c[2]+U[u,2]*r*ST+.5)); v=G[x,y,z] if 0<=x<a and 0<=y<b and 0<=z<d else 0
            if v!=last:
                if v==0:
                    for q in range(max(0,r-3,lo+4),min(m,r+4)): o[q]+=1
                    lo=r
                else:
                    for q in range(max(0,r-3,li+4),min(m,r+4)): w[q]+=1
                    li=r
            last=v
    return o/len(U),w/len(U)
@njit(cache=True,parallel=True)
def scan(G,C,U):
    out=np.zeros((len(C),9))
    for i in prange(len(C)):
        o,w=profile(G,C[i],U); best=-1.; bc=0.; rc=0; pre=np.zeros(NRAD); pr=np.zeros(NRAD,np.int64)
        for r in range(int(3/ST),NRAD):
            if o[r]>bc: bc=o[r]; rc=r
            pre[r]=bc; pr[r]=rc
        su=np.zeros(NRAD+1); sr=np.zeros(NRAD+1,np.int64)
        for r in range(NRAD-1,-1,-1):
            su[r]=su[r+1]; sr[r]=sr[r+1]
            if o[r]>su[r]: su[r]=o[r]; sr[r]=r
        for r in range(int(4/ST),NRAD-4):
            s=min(su[r+4]/.5,w[r]/.4,pre[r-4]/.35)
            if s>best: best=s; out[i,0]=su[r+4]; out[i,1]=w[r]; out[i,2]=pre[r-4]; out[i,3]=sr[r+4]*ST; out[i,4]=r*ST; out[i,5]=pr[r-4]*ST
            t=min(su[r+4]/.5,w[r]/.4)
            if t>out[i,6]: out[i,6]=t
        k=int(4/ST)+np.argmax(o[int(4/ST):]); out[i,7]=o[k]; out[i,8]=k*ST
    return out
def look(I,step=1.):
    G=box(I); C=np.stack(np.meshgrid(*[np.arange(1,s-1.5,step) for s in G.shape],indexing="ij"),-1).reshape(-1,3).astype(float); O=scan(G,C,U); s=np.minimum(np.minimum(O[:,0]/.5,O[:,1]/.4),O[:,2]/.35)
    def fine(k):
        D=C[k]+np.stack(np.meshgrid(*[np.arange(-1,1.01,.25)]*3,indexing="ij"),-1).reshape(-1,3); return D,scan(G,D,U)
    D,P=fine(np.argmax(s)); q=np.minimum(np.minimum(P[:,0]/.5,P[:,1]/.4),P[:,2]/.35); a=int(np.argmax(q)); E,Q=fine(np.argmax(O[:,7])); b=int(np.argmax(Q[:,7])); H,Z=fine(np.argmax(O[:,6])); 
    return dict(strict=float(q[a]),abc=P[a,:6].round(2).tolist(),centre=(D[a]+np.asarray(I).min(0)-2).round(2).tolist(),shell=float(Z[:,6].max()),ball=float(Q[b,7]),ball_r=float(Q[b,8]),ball_c=(E[b]+np.asarray(I).min(0)-2).round(2).tolist(),wall=float(max(O[O[:,0]>=.5,1].max(initial=0),P[:,1].max() if (P[:,0]>=.5).any() else 0)))
def tell(n,I): r=look(I); print("%-44s %5d points | strict score %.2f (1 = met): A %.2f B %.2f C %.2f at radii %.1f %.1f %.1f, centre %s | hollow sphere only %.2f | best ball: %.2f of the directions, radius %.1f, centre %s"%(n,len(I),r["strict"],*r["abc"],r["centre"],r["shell"],r["ball"],r["ball_r"],r["ball_c"])); return r
def squares(I): G=box(I).astype(int); return int(sum(np.abs(np.diff(G,axis=a)).sum() for a in range(3)))
def porous(seed):
    "a lumpy solid with small holes and no sphere in it, with SLIM's number of points and squares to within 10%. PLANTED BY US"
    r=np.random.default_rng(seed)
    while True:
        a=ND.gaussian_filter(r.normal(size=(34,)*3),r.uniform(.5,1.1)); b=ND.gaussian_filter(r.normal(size=(34,)*3),r.uniform(2.5,4.5)); x=np.stack(np.meshgrid(*[np.arange(34)-16.5]*3,indexing="ij"),-1); f=a/a.std()*r.uniform(.3,1.2)+b/b.std()-(np.linalg.norm(x,axis=-1)/11)**2; G=largest(f>np.sort(f.ravel())[-2850]); I=np.argwhere(G)
        if abs(len(I)-2711)<271 and abs(squares(I)-4710)<471: return I
if __name__=="__main__":
    g=np.stack(np.meshgrid(*[np.arange(-14,15)]*3,indexing="ij"),-1).reshape(-1,3); q=g+np.array([.3,.2,.1]); R=np.linalg.norm(q,axis=1); stalk=(np.hypot(q[:,0],q[:,1])<1.6)&(q[:,2]<0); lid=q[:,2]/np.maximum(R,1e-9)<.8
    print("PLANTED BY US"); shell=(R<12)&(R>9)
    for n,m in (("ball in a hollow sphere, with a stalk",shell|(R<5)|(stalk&(R<12))),("half ball in a hollow sphere, with a stalk",shell|((R<5)&(q[:,0]>0))|(stalk&(R<12))),("the same, hollow sphere open at the front",(shell&lid)|((R<5)&(q[:,0]>0))|(stalk&(R<12))),("smaller: spheres 8 and 6, ball 3.5, stalk",((R<8)&(R>6))|(R<3.5)|(stalk&(R<8))),("ball loose, deleted by Remesh: hollow sphere",shell),("plain ball of radius 8.6",R<8.6)): tell(n,g[m])
    print("SLIM"); s=tell("SLIM",slim()); print("   highest B at a centre where A is 0.50 or more: %.2f"%s["wall"])
    print("squares of SLIM's surface",squares(slim())); z=[look(porous(k)) for k in range(200)]; sc=np.array([x["strict"] for x in z]); bb=np.array([x["ball"] for x in z]); ra=np.array([x["abc"][3:] for x in z])
    print("TEST 5b, 200 lumps with holes, no sphere (PLANTED BY US): strict score median %.2f, 95%% %.2f, best %.2f; three shares met by %d of 200; SLIM higher than %.1f%%; median radii"%(*np.quantile(sc,[.5,.95,1]),(sc>=1).sum(),100*(sc<s["strict"]).mean()),np.median(ra,0),"; best ball median %.2f, 95%% %.2f, SLIM higher than %.1f%%"%(*np.quantile(bb,[.5,.95]),100*(bb<s["ball"]).mean()),flush=True)
    if sys.argv[1]=="none": sys.exit()
    S=[m for m in pickle.load(open(sys.argv[1],"rb"))]; by={}; [by.setdefault(m["name"],{}).setdefault(m["fill"],m) for m in S]; rng=np.random.default_rng(3); names=sorted(k for k in by if "parity" in by[k]); out=[]
    for k in rng.permutation(len(names))[:400]:
        m=by[names[k]]["parity"]; G=grid(m); sv=(2711/m["vol"])**(1/3)*m["n"]
        if sv>45: continue                                   # too thin to have the same number of points in this grid
        h=np.stack(np.meshgrid(*[np.arange(-25,26)]*3,indexing="ij"),-1).reshape(-1,3); i=np.floor(h/sv*m["n"]+(m["N"]-1)/2+.5).astype(int); ok=((i>=0)&(i<m["N"])).all(1); h,i=h[ok],i[ok]; I=h[G[tuple(i.T)]>0]; out.append((names[k],look(I)))
    st=np.array([o[1]["strict"] for o in out]); ba=np.array([o[1]["ball"] for o in out]); print(len(out),"other models brought to the same number of points")
    print("strict score: median %.2f, 95%% %.2f, best %.2f; met (1.00) by %d; SLIM %.2f is higher than %.1f%%"%(*np.quantile(st,[.5,.95,1]),(st>=1).sum(),s["strict"],100*(st<s["strict"]).mean())); print("   met by:",[o[0][:50] for o in out if o[1]["strict"]>=1][:12])
    print("best ball: median %.2f, 95%% %.2f; 0.70 or more in %.1f%%; SLIM %.2f is higher than %.1f%%"%(*np.quantile(ba,[.5,.95]),100*(ba>=.7).mean(),s["ball"],100*(ba<s["ball"]).mean()))
