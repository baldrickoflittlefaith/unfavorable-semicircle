"""Step 0c: does each mark spill into the next?   PY -B analysis/bar-marks/step0c.py WORK > analysis/bar-marks/step0c.txt"""
import sys; sys.path.insert(0,"analysis/bar-marks"); from common import *; W=sys.argv[1]
s=strip(np.load(f"{W}/brother.y.npy",mmap_mode="r")); i=full(s); c=cells(s[i]); R=c[:,:,[1,3]]; L=c[:,:,[0,2]]
h=np.histogram2d(R[:,1:9,0].ravel(),R[:,1:9,1].ravel(),bins=(np.arange(140,251,5),np.arange(30,246,5)))[0]; pk=[]
for u in range(h.shape[0]):
    for v in range(h.shape[1]):
        b=h[max(u-2,0):u+3,max(v-2,0):v+3]
        if h[u,v]==b.max() and h[u,v]>60: pk.append((h[u,v],142.5+5*u,32.5+5*v))
pk.sort(reverse=True); print("peaks of the right column (upper, lower level; marks in the box of 5 x 5 levels):",[(a,b,int(n)) for n,a,b in pk])
cen=kmeans2(R[:,1:9].reshape(-1,2),np.array([p[1:] for p in pk]),minit="matrix",iter=30)[0]; k=len(cen); sh=near(R,cen); d=np.sqrt(((R-cen[sh])**2).sum(-1))[:,1:9]; n=np.bincount(sh[:,1:9].ravel(),minlength=k)
print(k,"shapes; levels and share:",[(q.round().astype(int).tolist(),round(x/n.sum(),3)) for q,x in zip(cen,n)],"; distance from the middle of the shape: median",np.median(d).round(1))
print("L of the shapes, 1 to 7 apart:",link(sh,k).round(1).tolist(),"+-",spread(sh,k).round(1).tolist())
def share(keys): 
    v=L[:,1:9].reshape(-1,2); g=np.unique(np.stack([x.ravel() for x in keys],1),axis=0,return_inverse=True)[1].ravel(); N=np.bincount(g); r=0
    return [round(float(1-((v[:,j]-(np.bincount(g,v[:,j])/N)[g])**2).sum()/((v[:,j]-v[:,j].mean())**2).sum()),3) for j in(0,1)]
own,bef,aft=sh[:,1:9],sh[:,0:8],np.concatenate([sh[:,2:9],sh[:,9:10]],1); print("share of the variance of the left column (upper, lower pixel) explained by: own shape",share([own]),"| own and the one before",share([own,bef]),"| own and the one after",share([own,aft]),"| own, both sides",share([own,bef,aft]))
print("mean of the upper left pixel, own shape in rows, shape before in columns"); [print("  ",[int(L[:,1:9][(own==u)&(bef==v)][:,0].mean()) if ((own==u)&(bef==v)).sum()>9 else None for v in range(k)]) for u in range(k)]
print("lower left pixel"); [print("  ",[int(L[:,1:9][(own==u)&(bef==v)][:,1].mean()) if ((own==u)&(bef==v)).sum()>9 else None for v in range(k)]) for u in range(k)]
np.save(W+"/shapes.npy",cen)
