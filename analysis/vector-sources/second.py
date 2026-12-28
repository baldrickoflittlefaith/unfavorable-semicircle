"""STEP 4, second test.  PYTHON second.py WORK SO     Inner edges of a found drawing against the depth steps of the target, set beside 200 other drawings. The search has not used either."""
import sys; from search import *; from kind_maps import silhouette, K, C, off, top; from control import read; from library import describe
def depth(U):
    d=np.full((300,300),999.); x=((U[:,0]*K[0]+C[0]).round().astype(int)+off).clip(0,299); y=(top-(U[:,1]*K[1]+C[1]).round().astype(int)).clip(0,299); np.minimum.at(d,(y,x),U[:,2]); d=nd.grey_opening(nd.minimum_filter(d,3),7); return d
def steps(U):
    """inner depth steps of 5 levels or more, in the frame of to128(silhouette)"""
    m=silhouette(U); d=nd.median_filter(depth(U),5); e=(nd.maximum_filter(d,3)-nd.minimum_filter(d,3)>=5)&nd.binary_erosion(m,iterations=6); y,x=np.nonzero(m); y0,y1,x0,x1=y.min(),y.max()+1,x.min(),x.max()+1; k=122/max(y1-y0,x1-x0); a,b=np.nonzero(e); o=np.zeros((N,N),bool); o[(64+k*(a+.5-(y0+y1)/2)).astype(int).clip(0,N-1),(64+k*(b+.5-(x0+x1)/2)).astype(int).clip(0,N-1)]=1; return o
def edges(ps,box):
    t=np.zeros((N,N),int)
    for j,g in enumerate(svg.mask(ps,N,box)): t[g>0]=j+1
    return (nd.maximum_filter(t,3)!=nd.minimum_filter(t,3))
def warp(e,m,g,mirror,p):
    c=lambda m:(lambda q:(q[1].mean(),q[0].mean(),np.sqrt(m.sum())))(np.nonzero(m)); t=g[:,::-1] if mirror else g; T,l=c(t),c(m); k=np.exp(p[1])*T[2]/l[2]; y,x=np.nonzero(e); x=(x-l[0])*k; y=(y-l[1])*k; X=np.cos(p[0])*x-np.sin(p[0])*y+T[0]+p[2]; Y=np.sin(p[0])*x+np.cos(p[0])*y+T[1]+p[3]; o=np.zeros((N,N),bool); X,Y=X.round().astype(int),Y.round().astype(int); q=(X>=0)&(Y>=0)&(X<N)&(Y<N); o[Y[q],X[q]]=1; return o[:,::-1] if mirror else o
def score(a,b,inside):
    a=a&inside; b=b&inside
    if a.sum()<20 or b.sum()<20: return 99.
    return (nd.distance_transform_edt(~a)[b].mean()+nd.distance_transform_edt(~b)[a].mean())/2
def tops(ms):
    t=np.zeros(ms[0].shape,int)
    for j,g in enumerate(ms): t[g>0]=j+1
    return t
def frame_pieces(t,m300):
    """visible pieces (label map in the 300 frame) of 2% of the area or more, in the frame of to128(outline)"""
    y,x=np.nonzero(m300); y0,y1,x0,x1=y.min(),y.max()+1,x.min(),x.max()+1; k=122/max(y1-y0,x1-x0); Y,X=np.mgrid[:N,:N]; u=((Y+.5-64)/k+(y0+y1)/2-.5).round().astype(int).clip(0,299); v=((X+.5-64)/k+(x0+x1)/2-.5).round().astype(int).clip(0,299); t=t[u,v]; A=m300[u,v].sum(); return [t==j for j in np.unique(t) if j and (t==j).sum()>=.02*A]
def move(ms,m,g,mirror,p):
    t=g[:,::-1] if mirror else g; c=lambda m:(lambda q:(q[1].mean(),q[0].mean(),np.sqrt(m.sum())))(np.nonzero(m)); T,l=c(t),c(m); k=np.exp(p[1])*T[2]/l[2]; Y,X=np.mgrid[:N,:N]; x=X-T[0]-p[2]; y=Y-T[1]-p[3]; C_,S_=np.cos(p[0]),np.sin(p[0]); u=((-S_*x+C_*y)/k+l[1]).round().astype(int); v=((C_*x+S_*y)/k+l[0]).round().astype(int); q=(u>=0)&(v>=0)&(u<N)&(v<N); u,v=u.clip(0,N-1),v.clip(0,N-1); return [(lambda r:r[:,::-1] if mirror else r)((a[u,v]>0)&q) for a in ms]
def turned(e,g,n=200):
    """inner lines of the laid drawing, turned about the target's centre by 15 to 345 degrees, half of them mirrored"""
    y,x=np.nonzero(e); q=np.nonzero(g); cy,cx=q[0].mean(),q[1].mean(); r=np.random.default_rng(9); out=[]
    for i in range(n): a=np.radians(r.uniform(15,345)) if i%2 else r.uniform(0,2*np.pi); d=(x-cx)*(1 if i%2 else -1); X=(np.cos(a)*d-np.sin(a)*(y-cy)+cx).round().astype(int); Y=(np.sin(a)*d+np.cos(a)*(y-cy)+cy).round().astype(int); k=(X>=0)&(Y>=0)&(X<N)&(Y<N); o=np.zeros((N,N),bool); o[Y[k],X[k]]=1; out.append(o)
    return out
if __name__=="__main__":
    F=pickle.load(open(W+"/found.pkl","rb")); z=np.load(W+"/masks.npz"); cd=pick(W,30,seed=21,least=6); other=pick(W,200,seed=77,least=6); oth=[]
    for k,ps in other: b=svg.bbox(ps); M=svg.mask(ps,N,b); oth.append(edges(ps,b))
    o=F["out"][0]; font=lambda q:row(q)[0] in("fa","installed-fonts"); L=np.zeros((300,300),int)
    for j,m in enumerate(z["pieces"]): L[m]=j+1
    tg=[(0,z["points"],frame_pieces(L,silhouette(z["points"])),[i for i in range(300) if o["score"][i]>=.8 and not font(o["rows"][i])],"DUAL")]
    for c,(k,ps) in enumerate(cd):
        t=2+c; U,ms,_=extrude(ps,seed=300+c); o=F["out"][t]; is_=(name[o["rows"]]==F["true"][t][0])|F["true"][t][1][o["rows"]]; r=np.nonzero(is_)[0]; v=np.full((300,300),0); a=tops([m for m,f,b in sorted(ms,key=lambda q:-q[1])]); yy,xx=np.mgrid[:300,:300]; sx=((xx-off-C[0])/K[0]).round().astype(int); sy=((top-yy-C[1])/K[1]).round().astype(int); q=(sx>=0)&(sy>=0)&(sx<256)&(sy<256); v[q]=a[sy[q],sx[q]]; P=frame_pieces(v,silhouette(U))
        w=[]
        for i in np.nonzero(~is_)[0]:
            if not font(o["rows"][i]) and name[o["rows"][i]] not in [name[o["rows"][j]] for j in w]: w.append(i)
            if len(w)==5: break
        tg.append((t,U,P,list(r[:1]),"true")); tg.append((t,U,P,w,"wrong"))
    src=dict(read(W,sorted({tuple(row(F["out"][t]["rows"][i])[:3]) for t,_,_,I,_ in tg for i in I}))); res={"DUAL":[],"true":[],"wrong":[]}
    for t,U,P,I,kind in tg:
        g=F["T"][t]; s=steps(U); ins=nd.binary_erosion(g>0,iterations=4); o=F["out"][t]; r=np.array([score(e,s,ins) for e in oth])
        for i in I:
            q=row(o["rows"][i]); _,f=describe(src[tuple(q[:3])]); j=int(q[4])
            if q[3]=="path" and len(f)<2: continue
            box=svg.bbox(f if j<0 else [f[j]]); m=masks_of([o["rows"][i]])[0]; pl=(m,g,o["mirror"][i],o["p"][i]); e=warp(edges(f,box),*pl); a=score(e,s,ins); own=np.array([score(x,s,ins) for x in turned(e,g)]); M=svg.mask(f,N,box); big=np.argsort([-int(x.sum()) for x in M])[:80]; t_=tops(M); V=move([M[b] for b in big]+[t_==b+1 for b in big if (t_==b+1).sum()>20],*pl); c=np.median([max((p&v).sum()/max((p|v).sum(),1) for v in V) for p in P]) if P else np.nan
            res[kind].append((o["score"][i],(a<r).sum(),(a<own).sum(),c,len(P))); print("%-5s target %2d %-46s overlap %.3f | A lines miss by %.2f pixels, beats %3d of 200 other drawings | B beats %3d of 200 turns of itself | C %d pieces, middle overlap %.2f"%(kind,t,"|".join(q[:2])[-46:],o["score"][i],a,(a<r).sum(),(a<own).sum(),len(P),c),flush=True)
    R={k:np.array(v) for k,v in res.items()}; lim=np.nanmax(R["wrong"][:,3])
    for k,v in R.items(): print("%s: %d drawings; pass A %d, pass B %d; C middle %.2f, highest %.2f, above the limit of %.2f: %d; pass B and C: %d"%(k,len(v),(v[:,1]==200).sum(),(v[:,2]==200).sum(),np.nanmedian(v[:,3]),np.nanmax(v[:,3]),lim,(v[:,3]>lim).sum(),((v[:,3]>lim)&(v[:,2]==200)).sum()))
