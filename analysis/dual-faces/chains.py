"""Z2: chains of tools after Remesh; lists of triangles by three cutting rules. old.sh OLD chains.py old   or   (in OLD/work) python chains.py -- new"""
import bpy, bmesh, sys, os, numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from make import mod, arr, solid, old, tag
OUT={}
def cuts(me,nm):
    V,F=arr(me); tri=lambda k:np.array([[f[a] for a in t] for f in F for t in ([k(j) for j in range(len(f)-2)])],np.int32)
    OUT[nm+" | STL rule"]=(V,tri(lambda j:(0,1,2) if j==0 else (2,3,0) if j==1 else (0,j+1,j+2))); OUT[nm+" | fan rule"]=(V,tri(lambda j:(0,j+1,j+2)))
    b=bmesh.new(); b.from_mesh(me); T=b.calc_tessface() if old else b.calc_loop_triangles(); b.verts.index_update(); OUT[nm+" | Blender's own triangles"]=(V,np.array([[l.vert.index for l in t] for t in T],np.int32)); b.free()
    n=np.bincount([len(f) for f in F],minlength=6); print("RESULT %-60s %7d faces: %d of three corners, %d of four, %d of more"%(nm,len(F),n[3],n[4],n[5:].sum()),flush=True)
me=solid()
def T2Q(q):
    b=bmesh.new(); b.from_mesh(q); bmesh.ops.join_triangles(b,faces=b.faces[:],**(dict(angle_face_threshold=.7,angle_shape_threshold=.7))); z=bpy.data.meshes.new("z"); b.to_mesh(z); return z
for D,mode in ((7,"SMOOTH"),(7,"SHARP"),(8,"SMOOTH")):
    q=mod(me,("REMESH",dict(octree_depth=D,mode=mode,scale=.9))); n="Remesh %d %s"%(D,mode); cuts(q,n)
    if D==7:
        for m in ("BEAUTY","FIXED","SHORTEST_DIAGONAL"): t=mod(q,("TRIANGULATE",dict(quad_method=m))); cuts(t,n+", Triangulate "+m)
        cuts(T2Q(t),n+", Triangulate, Tris to Quads"); cuts(mod(q,("DECIMATE",dict(decimate_type="DISSOLVE",angle_limit=.1))),n+", Decimate planar")
        for k in (1,2): cuts(mod(q,("DECIMATE",dict(decimate_type="UNSUBDIV",iterations=k))),n+", Un-Subdivide %d"%k)
        cuts(mod(q,("REMESH",dict(octree_depth=6,mode="SMOOTH",scale=.9))),n+", Remesh 6")
    for r in (.9,.7,.5,.3,.1):
        cuts(mod(q,("DECIMATE",dict(ratio=r))),n+", Decimate %.1f"%r)
        if r in (.5,.1): cuts(mod(q,("DECIMATE",dict(ratio=r,use_collapse_triangulate=True))),n+", Decimate %.1f, triangulate"%r)
np.savez(("old" if old else "new")+"-chains.npz",names=np.array(list(OUT)),**{"%s%d"%(k,i):x[j] for i,x in enumerate(OUT.values()) for j,k in enumerate("VT")})
