"""Shared: read a model file as data, turn it into a solid on a grid, find the best overlap with a target.
A solid is a dict: name, fill, bits (packed grid of N^3 points), N, n (points along the longest side), vol (points inside), c (centroid, longest side = 1, box middle = 0)."""
import os; os.environ.setdefault("NUMBA_NUM_THREADS","4"); os.environ.setdefault("NUMBA_CACHE_DIR",os.environ.get("SLIM_CACHE","/tmp/slim-model-numba"))
import struct,io,json,gzip,zipfile,tarfile,itertools,numpy as np
from numba import njit,prange
from scipy import ndimage as ND
from scipy.spatial.transform import Rotation
RES=80
# ---------------------------------------------------------------- readers
def tris(faces): return np.array([(f[0],f[k],f[k+1]) for f in faces for k in range(1,len(f)-1)],np.int64).reshape(-1,3)
def r_obj(b):
    V=[];F=[]
    for l in b.decode("latin1").replace("\\\n"," ").splitlines():
        w=l.split()
        if not w: continue
        if w[0]=="v": V.append([float(x) for x in w[1:4]])
        elif w[0]=="f":
            f=[int(x.split("/")[0]) for x in w[1:]]; F.append([x-1 if x>0 else len(V)+x for x in f])
    return np.array(V,float),tris(F)
def r_off(b):
    w=[l.split("#")[0].split() for l in b.decode("latin1").splitlines()]; w=[x for x in w if x]; h=w[0][0].upper(); assert h.endswith("OFF") or h[:3]=="OFF" or h[0].isdigit(),h
    first=w[0][1:] if len(w[0])>1 and not h[0].isdigit() else None
    if h.startswith("OFF") and len(h)>3 and h[3:].isdigit(): first=[h[3:]]+w[0][1:]
    if h[0].isdigit(): head,i=w[0],1
    elif first: head,i=first,1
    else: head,i=w[1],2
    nv,nf=int(head[0]),int(head[1]); V=np.array([x[:3] for x in w[i:i+nv]],float); F=[[int(z) for z in x[1:1+int(x[0])]] for x in w[i+nv:i+nv+nf]]; return V,tris(F)
def r_stl(b):
    n=struct.unpack_from("<I",b,80)[0] if len(b)>=84 else -1
    if len(b)==84+50*n: V=np.frombuffer(b,np.dtype([("n","<f4",3),("v","<f4",(3,3)),("a","<u2")]),n,84)["v"].reshape(-1,3).astype(float)
    else: V=np.array([l.split()[1:4] for l in b.decode("latin1").splitlines() if l.strip().startswith("vertex")],float)
    return V,np.arange(len(V)).reshape(-1,3)
def r_ply(b):
    e=b.index(b"end_header"); h=b[:e].decode("latin1").split("\n"); p=b.index(b"\n",e)+1; fm=[l.split()[1] for l in h if l.startswith("format")][0]; el=[]
    ty={"char":"i1","int8":"i1","uchar":"u1","uint8":"u1","short":"i2","int16":"i2","ushort":"u2","uint16":"u2","int":"i4","int32":"i4","uint":"u4","uint32":"u4","float":"f4","float32":"f4","double":"f8","float64":"f8"}
    for l in h:
        w=l.split()
        if w[:1]==["element"]: el.append([w[1],int(w[2]),[]])
        elif w[:1]==["property"]: el[-1][2].append((w[-1],w[1:-1]))
    V=None;F=[]
    if fm=="ascii":
        L=b[p:].decode("latin1").split("\n"); i=0
        for n,c,pr in el:
            R=[x.split() for x in L[i:i+c]]; i+=c
            if n=="vertex": k=[q[0] for q in pr]; V=np.array([[r[k.index(a)] for a in "xyz"] for r in R],float)
            elif n=="face": F=[[int(z) for z in r[1:1+int(r[0])]] for r in R]
    else:
        o="<" if "little" in fm else ">"
        for n,c,pr in el:
            if all(q[1][0]!="list" for q in pr):
                d=np.dtype([(q[0],o+ty[q[1][0]]) for q in pr]); A=np.frombuffer(b,d,c,p); p+=c*d.itemsize
                if n=="vertex": V=np.stack([A[a] for a in "xyz"],1).astype(float)
            else:
                try:      # every face with the same number of corners
                    k=int(np.frombuffer(b,o+ty[pr[0][1][1]],1,p)[0]); d=np.dtype([(q[0],o+ty[q[1][0]]) if q[1][0]!="list" else (q[0],[("k",o+ty[q[1][1]]),("v",o+ty[q[1][2]],k)]) for q in pr]); A=np.frombuffer(b,d,c,p); q=A[pr[0][0]]
                    assert len(pr)==1 and (q["k"]==k).all(); F=q["v"].astype(int); p+=c*d.itemsize
                except Exception:
                    G=[]
                    for _ in range(c):
                        for q in pr:
                            if q[1][0]=="list":
                                a=np.dtype(o+ty[q[1][1]]); z=np.dtype(o+ty[q[1][2]]); k=int(np.frombuffer(b,a,1,p)[0]); p+=a.itemsize; x=np.frombuffer(b,z,k,p).tolist(); p+=k*z.itemsize
                                if "ind" in q[0]: G.append(x)
                            else: p+=np.dtype(ty[q[1][0]]).itemsize
                    if n=="face": F=G
    return V,tris(F) if not isinstance(F,np.ndarray) or F.shape[1]!=3 else F.astype(np.int64)
def r_glb(b):
    assert b[:4]==b"glTF"; ver=struct.unpack_from("<I",b,4)[0]
    if ver==1:
        n=struct.unpack_from("<I",b,12)[0]; J=json.loads(b[20:20+n]); B=b[20+n:]
    else:
        n=struct.unpack_from("<I",b,12)[0]; J=json.loads(b[20:20+n]); m=struct.unpack_from("<I",b,20+n)[0]; B=b[28+n:28+n+m]
    g=lambda k,i:J[k][i]; ct={5120:"i1",5121:"u1",5122:"<i2",5123:"<u2",5125:"<u4",5126:"<f4"}; nc={"SCALAR":1,"VEC2":2,"VEC3":3,"VEC4":4,"MAT4":16}
    def acc(i):
        a=g("accessors",i); v=g("bufferViews",a["bufferView"]); d=np.dtype(ct[a["componentType"]]); k=nc[a["type"]]; st=v.get("byteStride",0) or a.get("byteStride",0) or k*d.itemsize; o=v.get("byteOffset",0)+a.get("byteOffset",0)
        x=np.stack([np.frombuffer(B[o+q*d.itemsize:],np.uint8,(a["count"]-1)*st+d.itemsize) if 0 else np.ndarray((a["count"],),d,B,o+q*d.itemsize,(st,)) for q in range(k)],1).astype(float)
        if a.get("normalized"): x/=np.iinfo(d).max
        return x
    V=[];F=[];o=[0]
    def walk(i,M):
        nd=g("nodes",i)
        if "matrix" in nd: L=np.array(nd["matrix"],float).reshape(4,4).T
        else:
            L=np.eye(4); L[:3,:3]=Rotation.from_quat(nd.get("rotation",[0,0,0,1])).as_matrix()@np.diag(nd.get("scale",[1,1,1])); L[:3,3]=nd.get("translation",[0,0,0])
        M=M@L
        for mi in ([nd["mesh"]] if "mesh" in nd else nd.get("meshes",[])):
            for p in g("meshes",mi)["primitives"]:
                if p.get("mode",4)!=4: continue
                x=acc(p["attributes"]["POSITION"]); f=acc(p["indices"]).astype(int).reshape(-1,3) if "indices" in p else np.arange(len(x)).reshape(-1,3); V.append(x@M[:3,:3].T+M[:3,3]); F.append(f+o[0]); o[0]+=len(x)
        for c in nd.get("children",[]): walk(c,M)
    s=J.get("scene",0 if isinstance(J["scenes"],list) else next(iter(J["scenes"])))
    for i in g("scenes",s).get("nodes",[]): walk(i,np.eye(4))
    return np.concatenate(V),np.concatenate(F)
READ={"obj":r_obj,"off":r_off,"stl":r_stl,"ply":r_ply,"glb":r_glb}
def models(path):
    "yields (name, V, F) or (name, None, reason) for a file or an archive read in memory"
    n=os.path.basename(path); e=n.lower().rsplit(".",1)[-1]
    def one(nm,b,e):
        try: V,F=READ[e](b); return nm,V,F
        except Exception as x: return nm,None,"unreadable: "+type(x).__name__+" "+str(x)[:60]
    if e in READ: yield one(n,open(path,"rb").read(),e)
    elif e=="npz": z=np.load(path); yield n,z["V"].astype(float),z["F"].astype(np.int64)
    elif e=="zip":
        z=zipfile.ZipFile(path)
        for i in z.infolist():
            x=i.filename.lower().rsplit(".",1)[-1]
            if x in READ and "__MACOSX" not in i.filename and i.file_size<1.2e8: yield one(n+"!"+i.filename,z.read(i),x)
    elif n.endswith((".tar.gz",".tgz")):
        for i in (t:=tarfile.open(path)):
            x=i.name.lower().rsplit(".",1)[-1]
            if i.isfile() and x in READ and i.size<1.2e8 and "/." not in i.name: yield one(n+"!"+i.name,t.extractfile(i).read(),x)
    elif e=="gz": yield one(n,gzip.open(path).read(),n.lower().rsplit(".",2)[-2])
    else: yield n,None,"type not read"
# ---------------------------------------------------------------- solids
@njit(cache=True)
def rays(T,N,ax):
    "crossings along one axis: parity and winding of every grid point (grid points at whole numbers)"
    a,b=(ax+1)%3,(ax+2)%3; X=np.zeros((N,N,N+1),np.int32); W=np.zeros((N,N,N+1),np.int32); ea,eb=1.3e-5,2.7e-5
    for t in range(len(T)):
        p=T[t]; a0,a1,a2=p[0,a]-ea,p[1,a]-ea,p[2,a]-ea; b0,b1,b2=p[0,b]-eb,p[1,b]-eb,p[2,b]-eb; D=(a1-a0)*(b2-b0)-(a2-a0)*(b1-b0)
        if D==0: continue
        for i in range(max(0,int(np.ceil(min(a0,a1,a2)))),min(N-1,int(np.floor(max(a0,a1,a2))))+1):
            for j in range(max(0,int(np.ceil(min(b0,b1,b2)))),min(N-1,int(np.floor(max(b0,b1,b2))))+1):
                w0=(a1-i)*(b2-j)-(a2-i)*(b1-j); w1=(a2-i)*(b0-j)-(a0-i)*(b2-j); w2=D-w0-w1
                if (D>0 and w0>=0 and w1>=0 and w2>0) or (D<0 and w0<=0 and w1<=0 and w2<0):
                    z=(w0*p[0,ax]+w1*p[1,ax]+w2*p[2,ax])/D; k=min(N,max(0,int(np.ceil(z)))); X[i,j,k]^=1; W[i,j,k]+=1 if D>0 else -1
    P=np.zeros((N,N,N),np.uint8); Q=np.zeros((N,N,N),np.uint8)
    for i in range(N):
        for j in range(N):
            x=0; w=0
            for k in range(N):
                x^=X[i,j,k]; w+=W[i,j,k]; P[i,j,k]=x; Q[i,j,k]=w!=0
    return P,Q
@njit(cache=True)
def touch(T,N,M):
    "marks the grid boxes (centred on grid points) that the triangles pass through, by samples 0.4 apart"
    for t in range(len(T)):
        p=T[t]; L=max(np.sqrt(((p[1]-p[0])**2).sum()),np.sqrt(((p[2]-p[0])**2).sum()),np.sqrt(((p[2]-p[1])**2).sum())); m=int(L/.4)+1
        for i in range(m+1):
            for j in range(m+1-i):
                u=i/m; v=j/m; q=p[0]+u*(p[1]-p[0])+v*(p[2]-p[0]); M[int(round(q[0])),int(round(q[1])),int(round(q[2]))]=1
def cross(T,N):
    P=np.zeros((N,)*3,np.uint8); Q=P.copy()
    for ax in range(3):
        p,q=rays(T,N,ax); inv=np.argsort([(ax+1)%3,(ax+2)%3,ax]); P+=p.transpose(inv); Q+=q.transpose(inv)
    return P>=2,Q>=2
def pack(name,fill,G,n):
    v=int(G.sum()); N=G.shape[0]
    if v<30: return None
    return dict(name=name,fill=fill,bits=np.packbits(G),N=N,n=n,vol=v,c=((np.argwhere(G).mean(0))-(N-1)/2)/n)
def grid(s): return np.unpackbits(s["bits"],count=s["N"]**3).reshape((s["N"],)*3).astype(np.uint8)
def solids(name,V,F,n=RES):
    "the fills: parity (as Remesh: an overlap of two parts is hollow), full (everything enclosed), and piece (the largest connected piece alone, if it differs)"
    F=F[(F>=0).all(1)&(F<len(V)).all(1)]; V=V.astype(float); u=np.unique(F); lo,hi=V[u].min(0),V[u].max(0); side=(hi-lo).max()
    if not np.isfinite(side) or side<=0: return []
    N=n+5; T=((V-(lo+hi)/2)/side*n+(N-1)/2)[F]; T=T[np.isfinite(T).all((1,2))]; P,Q=cross(T,N); M=np.zeros((N,)*3,np.uint8); touch(T,N,M); H=ND.binary_fill_holes(M); H=ND.binary_erosion(H)|P|Q
    m=29; K=largest(cross((T-(N-1)/2)*m/n+(m+4)/2,m+5)[0]); K=ND.binary_dilation(K,ND.generate_binary_structure(3,1)); i=np.rint((np.arange(N)-(N-1)/2)*m/n+(m+4)/2).astype(int); L=P&K[np.ix_(i,i,i)]      # what Remesh keeps at Depth 5, Scale 0.9
    return [s for s in (pack(name,"parity",P,n),pack(name,"full",ND.binary_fill_holes(H),n),pack(name,"piece",L,n) if L.sum()<.9*P.sum() else None) if s]
def solid_points(name,P,n=30):
    "from points on a surface only: boxes touched, closed by one step, filled"
    lo,hi=P.min(0),P.max(0); side=(hi-lo).max(); N=n+7; g=np.rint((P-(lo+hi)/2)/side*n+(N-1)/2).astype(int); M=np.zeros((N,)*3,bool); M[tuple(g.T)]=1; M=ND.binary_closing(M,ND.generate_binary_structure(3,1)); s=pack(name,"points",ND.binary_fill_holes(M),n); return [s] if s else []
# ---------------------------------------------------------------- search
NR=2304; _g=np.arange(NR)+.5; _a,_b=2*np.pi*_g/np.sqrt(2),2*np.pi*_g/1.533751168755204288118041; _r,_R=np.sqrt(_g/NR),np.sqrt(1-_g/NR)
FREE=Rotation.from_quat(np.c_[_r*np.sin(_a),_r*np.cos(_a),_R*np.sin(_b),_R*np.cos(_b)]).as_matrix(); FREE=np.concatenate([FREE,FREE@np.diag([-1,1,1.])])
AXIS=np.array([np.eye(3)[list(p)]*np.array(s)[:,None] for p in itertools.permutations(range(3)) for s in itertools.product((1,-1),repeat=3)],float)
@njit(cache=True)
def hits(X,G,N,n,A,s,t):
    h=0; c=(N-1)/2; q=n/s
    for i in range(len(X)):
        x=X[i,0]-t[0]; y=X[i,1]-t[1]; z=X[i,2]-t[2]      # grid point -> model: A^T (g-t) / s
        a=int(np.floor((A[0,0]*x+A[1,0]*y+A[2,0]*z)*q+c+.5)); b=int(np.floor((A[0,1]*x+A[1,1]*y+A[2,1]*z)*q+c+.5)); d=int(np.floor((A[0,2]*x+A[1,2]*y+A[2,2]*z)*q+c+.5))
        if 0<=a<N and 0<=b<N and 0<=d<N: h+=G[a,b,d]
    return h
@njit(cache=True)
def iou(X,G,N,n,vol,A,s,t): e=vol*(s/n)**3; h=min(float(hits(X,G,N,n,A,s,t)),e); return h/(len(X)+e-h)      # quick: the model's points are counted from its volume
@njit(cache=True)
def exact(X,G,N,n,A,s,t):
    "overlap with the model's own points on the target's grid counted one by one"
    h=hits(X,G,N,n,A,s,t); m=0; c=(N-1)/2; q=n/s; r=.5*s+1; e=np.zeros(3)
    for k in range(3): e[k]=r*(abs(A[k,0])+abs(A[k,1])+abs(A[k,2]))
    for i in range(int(np.ceil(t[0]-e[0])),int(np.floor(t[0]+e[0]))+1):
        for j in range(int(np.ceil(t[1]-e[1])),int(np.floor(t[1]+e[1]))+1):
            for k in range(int(np.ceil(t[2]-e[2])),int(np.floor(t[2]+e[2]))+1):
                x=i-t[0]; y=j-t[1]; z=k-t[2]; a=int(np.floor((A[0,0]*x+A[1,0]*y+A[2,0]*z)*q+c+.5)); b=int(np.floor((A[0,1]*x+A[1,1]*y+A[2,1]*z)*q+c+.5)); d=int(np.floor((A[0,2]*x+A[1,2]*y+A[2,2]*z)*q+c+.5))
                if 0<=a<N and 0<=b<N and 0<=d<N: m+=G[a,b,d]
    return h/(len(X)+m-h)
@njit(cache=True)
def small(k,w):
    c,s=np.cos(w),np.sin(w); R=np.eye(3); a,b=(k+1)%3,(k+2)%3; R[a,a]=c; R[b,b]=c; R[a,b]=-s; R[b,a]=s; return R
@njit(cache=True)
def climb(X,G,N,n,vol,A,s,t,turn):
    best=iou(X,G,N,n,vol,A,s,t); h=1.
    while h>.06:
        up=False
        for k in range(7 if turn else 4):
            for sg in (-1.,1.):
                A2,s2,t2=A,s,t.copy()
                if k<3: t2[k]+=sg*1.5*h
                elif k==3: s2=s*(1+sg*.05*h)
                else: A2=small(k-4,sg*.16*h)@A
                v=iou(X,G,N,n,vol,A2,s2,t2)
                if v>best+1e-9: best,A,s,t,up=v,A2,s2,t2,True
        if not up: h/=2
    return best,A,s,t
@njit(cache=True,parallel=True)
def starts(X,cx,G,N,n,vol,cm,turns,S,D):
    m=len(turns)*len(S)*len(D); out=np.zeros(m)
    for r in prange(len(turns)):
        A=turns[r]; w=A@cm
        for i in range(len(S)):
            for j in range(len(D)): out[(r*len(S)+i)*len(D)+j]=iou(X,G,N,n,vol*len(X)/cx[3],A,S[i],cx[:3]+D[j]-S[i]*w)/1.
    return out
@njit(cache=True,parallel=True)
def climbs(X,G,N,n,vol,As,Ss,Ts,turn):
    m=len(As); v=np.zeros(m); A=As.copy(); S=Ss.copy(); T=Ts.copy()
    for i in prange(m): v[i],A[i],S[i],T[i]=climb(X,G,N,n,vol,As[i],Ss[i],Ts[i],turn)
    return v,A,S,T
D27=np.array(list(itertools.product((-3.,0.,3.),repeat=3))); D1=np.zeros((1,3))
class Target:
    def __init__(s,I,seed=0):
        s.X=np.asarray(I,float); s.c=s.X.mean(0); s.sub=s.X[np.random.default_rng(seed).permutation(len(s.X))[:500]]
    def match(s,m,free=True,top=16):
        "best overlap: (right-angle score, A, scale, shift), (free score, ...). Scale = boxes along the model's longest side"
        G=grid(m); N,n,vol=m["N"],float(m["n"]),float(m["vol"]); sv=n*(len(s.X)/vol)**(1/3); cx=np.r_[s.c,len(s.X)]; out=[]
        for tn,S,D,tr in ((AXIS,sv*np.array([.92,1.,1.09]),D27,False),(FREE,sv*np.array([1.]),D1,True))[:2 if free else 1]:
            v=starts(s.sub,cx,G,N,n,vol,m["c"],tn,S,D); o=np.argsort(-v)[:top if not tr else 2*top]; r=o//(len(S)*len(D)); As=tn[r]; Ss=S[(o//len(D))%len(S)]; Ts=s.c+D[o%len(D)]-Ss[:,None]*(As@m["c"])
            if tr: As=np.concatenate([As,out[0][1][None]]); Ss=np.r_[Ss,out[0][2]]; Ts=np.concatenate([Ts,out[0][3][None]])
            v,A,S2,T=climbs(s.X,G,N,n,vol,As,Ss,Ts,tr); j=np.argsort(-v)[:4]; v=np.full(len(v),-1.); v[j]=[exact(s.X,G,N,n,A[z],S2[z],T[z]) for z in j]; i=int(np.argmax(v)); out.append((float(v[i]),A[i],float(S2[i]),T[i]))
        return out
def largest(G): l,k=ND.label(G,ND.generate_binary_structure(3,2)); return l==1+np.argmax(np.bincount(l.ravel())[1:]) if k else G
def remesh_like(V,F,scale,rng,turn=None,L=32):
    "inside points as Remesh takes them: parity on the grid points of a cube of 32, largest piece kept. PLANTED BY US"
    V=V@turn.T if turn is not None else V; u=np.unique(F); lo,hi=V[u].min(0),V[u].max(0); side=(hi-lo).max()/scale; T=((V-(lo+hi)/2)/side*L+L/2+rng.uniform(-.5,.5,3))[F]; return np.argwhere(largest(cross(T,L+1)[0]))
def slim(): return np.loadtxt("analysis/slim-mesh/inside.csv",delimiter=",",skiprows=1,dtype=int)
