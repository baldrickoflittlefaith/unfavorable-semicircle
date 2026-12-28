"""U1: Un-Subdivide and Collapse after Remesh, STL rule. old.sh OLD unsub.py old | (in OLD/work) python unsub.py -- new"""
import bpy, sys, os, numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from make import mod, arr, solid, old, tag
def ball():
    n,m=96,192; V=[]; F=[]
    for i in range(n+1):
        for j in range(m): t,p=np.pi*(i+.5)/(n+1),2*np.pi*j/m; r=1+.12*np.sin(5*p+.4)*np.sin(t)**2+.08*np.cos(7*t+1); V.append((1.13*r*np.sin(t)*np.cos(p)+.01,1.1*r*np.sin(t)*np.sin(p),.585*r*np.cos(t)))
    F=[(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n) for j in range(m)]+[tuple(range(m-1,-1,-1))[::-1][::1],tuple(range(n*m,n*m+m))[::-1]]; me=bpy.data.meshes.new("b"); me.from_pydata(V,[],F); return me
OUT={}
def keep(me,n):
    V,F=arr(me); T=np.array([t for f in F for t in ([(f[0],f[1],f[2])] if len(f)==3 else [(f[0],f[1],f[2]),(f[2],f[3],f[0])] if len(f)==4 else [])],np.int32); OUT[n]=(V,T); c=np.bincount([len(f) for f in F],minlength=6); print("RESULT %-34s %8d faces, three corners %d, four %d, more %d"%(n,len(F),c[3],c[4],c[5:].sum()),flush=True)
for s,me in (("layers",solid()),("ball",ball())):
    for D,mode in ((7,"SMOOTH"),(8,"SMOOTH")):          # depth 9 and Sharp at 8 were begun and stopped: too slow
        q=mod(me,("REMESH",dict(octree_depth=D,mode=mode,scale=.9))); n="%s %d %s"%(s,D,mode); keep(q,n+" plain")
        for k in (1,2,3,6): keep(mod(q,("DECIMATE",dict(decimate_type="UNSUBDIV",iterations=k))),n+" unsub %d"%k)
        if D==7: [keep(mod(q,("DECIMATE",dict(ratio=r))),n+" collapse %.1f"%r) for r in (.4,.3,.2)]
np.savez(("old" if old else "new")+"-unsub.npz",names=np.array(list(OUT)),**{"%s%d"%(k,i):x[j] for i,x in enumerate(OUT.values()) for j,k in enumerate("VT")})
