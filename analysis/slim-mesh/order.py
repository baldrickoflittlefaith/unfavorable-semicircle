import sys,pickle,itertools; o=sys.argv[1]
import numpy as np
at,cell,orient,tri,L,lab=pickle.load(open(o+"/join.pkl","rb")); R=[lambda p:p,lambda p:(p[2],p[0],p[1]),lambda p:(p[1],p[2],p[0])]
i=max(at,key=lambda i:len(at[i])); t=[];p=[];ax=[]
for f,r,s in orient[i]:
    q=np.array(R[r]((0,0,0)))+s
    for k,a in tri[f]: t.append(k);p.append(q);ax.append((a+r)%3)
t=np.array(t);p=np.array(p);ax=np.array(ax); k=np.argsort(t); t,p,ax=t[k],p[k],ax[k]; print(len(t),"triangles of the patch; place of corner A along the list (first 30)"); print([tuple(x) for x in p[:30].tolist()]); print("axis of the square (0,1,2)",ax[:60].tolist())
rng=np.random.default_rng(0); a=rng.integers(0,len(t),40000);b=rng.integers(0,len(t),40000); k=a<b; a,b=a[k],b[k]
def code(q,perm):
    c=np.zeros(len(q),int)
    for bit in range(5,-1,-1):
        for d in perm: c=c*2+((q[:,d]>>bit)&1)
    return c
def rev(c): x,y=c[a],c[b]; m=x!=y; return (x[m]>y[m]).mean()
res=[]
lo=p.min(0)
for perm in itertools.permutations(range(3)):
    for flip in itertools.product((0,1),repeat=3):
        q=p-lo; q=np.where(flip,q.max(0)-q,q)
        for sx in itertools.product(range(0,32),repeat=1): pass
        cur=[0,0,0]; best=rev(code(q,perm))
        for _ in range(3):
            for d in range(3):
                for v in range(32):
                    s=cur.copy(); s[d]=v; e=rev(code(q+s,perm)); 
                    if e<best: best,cur=e,s
        res.append((round(float(best),4),perm,flip,tuple(cur)))
res.sort(); print("pairs in the wrong order, best six:",res[:6]); print("worst",res[-1])
q0=p.copy(); p=p[rng.permutation(len(p))]; e=[]
for perm in itertools.permutations(range(3)):
    q=p-lo; e.append(min(rev(code(q+[x,y,z],perm)) for x in range(0,32,4) for y in range(0,32,4) for z in range(0,32,4)))
print("shuffled places, best",min(e))
np.savez(o+"/patch.npz",t=t,p=q0,ax=ax)
