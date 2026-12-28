"""1b': do groups share edges, and do these run opposite ways, as in a mesh?  PYTHON -B edges.py WORK"""
import sys, itertools, collections, numpy as np; from place import groups; W=sys.argv[1]; TOL=.6; BIG=1.2
def run(n,T,lags=64,quiet=False):
    big=np.linalg.norm(T-np.roll(T,1,1),axis=2).min(1)>BIG; op=same=0; tot=0; tab=collections.Counter(); byl=[]; r=np.random.default_rng(0); one=np.zeros((3,3))
    for l in range(1,lags+1):
        ok=big[:-l]&big[l:]; a,b=T[:-l][ok],T[l:][ok]; m=np.linalg.norm(a[:,:,None]-b[:,None],axis=3)<TOL; o=s=0; tot+=len(a)
        if l==1: one=m.mean(0)
        for i in range(3):
            for j in range(3):
                i2,j2=(i+1)%3,(j+1)%3; x=(m[:,i,j2]&m[:,i2,j]).sum(); y=(m[:,i,j]&m[:,i2,j2]).sum(); o+=x; s+=y
                if l==1: tab[f"edge {i+1}{i2+1} = {j2+1}{j+1}'"]+=int(x); tab[f"SAME WAY {i+1}{i2+1} = {j+1}{j2+1}'"]+=int(y)
        op+=o; same+=s; byl.append((l,len(a),int(o),int(s)))
    if not quiet:
        print(f"\n{n}: {big.sum()} of {len(T)} groups have all sides over {BIG}; shared edges with the next {lags} groups: opposite ways {op}, same way {same} = {op/max(op+same,1):.3f} opposite"); print("   by lag (pairs, opposite, same):",byl[:8]); print("   next group, corners that meet (%):",(one*100).round(1).tolist()); k=byl[0][1]; print("   next group, share of pairs with this edge in common:",", ".join("%s %.1f%%"%(a,100*c/k) for a,c in tab.most_common(6)))
    return op,same
if __name__=="__main__":
    D=groups(W,"dual"); F=groups(W,"fend"); run("DUAL",D); run("DUAL first half",D[:98560]); run("DUAL second half",D[98560:]); run("FEND",F)
    for d in (7,8): run(f"our Remesh control, depth {d}, after the video",np.load(f"{W}/dual-ctl{d}.npy"))
    r=np.random.default_rng(1); c=D.mean(1,keepdims=True); q=r.normal(size=(len(D),4)); q/=np.linalg.norm(q,axis=1)[:,None]; w,x,y,z=q.T; M=np.stack([1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w),2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w),2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)],1).reshape(-1,3,3); run("DUAL, each group turned at random about its middle",np.einsum("nij,nkj->nki",M,D-c)+c)
    p=np.argsort(r.random((len(D),3)),1); run("DUAL, places shuffled in each group",np.take_along_axis(D,p[:,:,None],1))
