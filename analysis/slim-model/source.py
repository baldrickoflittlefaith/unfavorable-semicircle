"""Test 4e: which kind of source gives a solid as pierced as SLIM's?   usage: source.py COLLECTION.pkl"""
import sys,pickle; sys.path.insert(0,"analysis/slim-model"); from lib import *; from geometry import euler,hollow,squares
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
rng=np.random.default_rng(4); C={}
for n,V,F in pickle.load(open(sys.argv[1]+".keep","rb")):
    u,i=np.unique(np.round(V/np.ptp(V,0).max(),6),axis=0,return_inverse=True); f=i.ravel()[F]; e=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1); e=e[e[:,0]!=e[:,1]]; _,c=np.unique(e,axis=0,return_counts=True); k=connected_components(coo_matrix((np.ones(len(e)),e.T),(len(u),)*2))[1]; k=len(np.unique(k[f.ravel()])); I=remesh_like(V,F,.85,rng)
    if len(I)<800: continue
    C.setdefault("open edges" if (c%2).any() else "closed, one part" if k==1 else "closed, several parts",[]).append((euler(I)[0],hollow(I),squares(I)/len(I)**(2/3),n,k,len(I)))
print("SLIM: tunnels 59, enclosed share 0.171, squares/points^(2/3) 24.2. Models remeshed by this project at Scale 0.85, Depth 5, at least 800 points inside. Holes of open models are NOT patched as Blender would, so that class is only a rough guide")
for k,v in C.items(): x=np.array([a[:3] for a in v]); print("%-22s %3d models | tunnels median %.0f, 95%% %.0f, most %.0f; 40 or more in %d | enclosed median %.3f, 95%% %.3f | squares/points^(2/3) median %.1f, 95%% %.1f"%(k,len(v),*np.quantile(x[:,0],[.5,.95,1]),(x[:,0]>=40).sum(),*np.quantile(x[:,1],[.5,.95]),*np.quantile(x[:,2],[.5,.95]))); [print("      ",a[0],"tunnels",round(a[1],3),round(a[2],1),a[4],"parts",a[5],"points",a[3]) for a in sorted(v,reverse=True)[:3]]
