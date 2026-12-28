"""R1: the fingerprint of marching cubes, cells in halving order.  PYTHON -B mc.py LUTS     LUTS: skimage/measure/_marching_cubes_lewiner_luts.py (read as text: the classic table and Lewiner's edge numbers)"""
import sys, re, base64, itertools, numpy as np
s=open(sys.argv[1]).read(); m=re.search(r"CASESCLASSIC\s*=\s*\(\s*\((\d+),\s*(\d+)\),\s*\"\"\"(.*?)\"\"\"",s,re.S) or re.search(r"CASESCLASSIC\s*=\s*\(([^)]*)\)\s*,\s*\"\"\"(.*?)\"\"\"",s,re.S)
T=np.frombuffer(base64.b64decode(m.groups()[-1]),np.int8).reshape(256,-1); print("table",T.shape,"case 3:",T[3][:7].tolist(),"case 6:",T[6][:7].tolist())
C=np.array([(0,0,0),(1,0,0),(1,1,0),(0,1,0),(0,0,1),(1,0,1),(1,1,1),(0,1,1)]); E=[(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]
from finger import kinds, K, morton
def shape(k,p):
    x,y,z=p[...,0]-.013,p[...,1]+.021,p[...,2]-.007
    if k=="ball": return .43-np.sqrt(x*x+y*y+z*z)
    r=np.random.RandomState(4); f=np.full(x.shape,-1.)
    for i in range(18):
        big=i<3; R=.34 if big else r.uniform(.05,.16); c=r.uniform(-.06,.06,2) if big else r.uniform(-.28,.28,2); a=np.arctan2(y-c[1],x-c[0]); q=R*(1+.12*np.sin(3*a+i)+.07*np.sin(7*a+2*i)); z0=(-.2,-.11,-.02,.08)[i%4]+r.uniform(0,.004); z1=z0+r.uniform(.05,.14); f=np.maximum(f,np.minimum(q-np.hypot(x-c[0],y-c[1]),np.minimum(z-z0,z1-z)))
    return f
def polygonise(k,n):
    g=(np.arange(n+1)/n-.5); f=shape(k,np.stack(np.meshgrid(g,g,g,indexing="ij"),-1)); I=f>0; b=np.zeros((n,n,n),int)
    for i,c in enumerate(C): b|=I[c[0]:n+c[0],c[1]:n+c[1],c[2]:n+c[2]].astype(int)<<i
    cell=np.argwhere((b>0)&(b<255)); o=np.argsort(morton((cell+.5)/n),kind="stable"); cell=cell[o]; cs=b[tuple(cell.T)]; N=(n+1)**3; idx=lambda q:(q[:,0]*(n+1)+q[:,1])*(n+1)+q[:,2]; e=np.zeros((len(cell),12),np.int64)
    for j,(u,v) in enumerate(E): a,d=idx(cell+C[u]),idx(cell+C[v]); e[:,j]=np.minimum(a,d)*N+np.maximum(a,d)
    t=T[cs]; cnt=(t>=0).sum(1)//3; w=np.repeat(np.arange(len(cell)),cnt); h=np.concatenate([np.arange(c) for c in cnt]); Q=np.stack([e[w,t[w,3*h+j]] for j in range(3)],1); return Q,np.bincount(cnt,minlength=6)[1:]/len(cell),len(cell)
if __name__=="__main__":
    print("shared edges with the next triangle: all | DUAL's three kinds | their share | with the one after | other kinds")
    for k in ("ball","layers"):
        for n in (64,128):
            Q,c,N=polygonise(k,n)
            for nm,q in (("table as it is",Q),("each triangle read backwards",Q[:,::-1])): r=kinds(q,1); s=sum(r.values()); th=[r[x] for x in K]; o=sorted(((v,a) for a,v in r.items() if a not in K),reverse=True)[:2]; print("  %-7s %3d a side, %-29s %7d triangles, %d cells | %.3f | %s | %.2f | %.3f |"%(k,n,nm,len(q),N,s," ".join("%.3f"%x for x in th),sum(th)/s,sum(kinds(q,2).values())),["%s %.3f"%(a,v) for v,a in o],"triangles a cell 1 to 5:",c.round(2))
