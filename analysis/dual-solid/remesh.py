"""M2: chains of the old Blender on a solid.  old.sh OLD remesh.py NAME chain chain ...   (copied next to old.sh for the run, or HERE as /s). Reads /w/NAME.npz (V in the cube, 0 to 1; F), writes /w/NAME@chain.npz
chain: Mode-depth[+step[=value]]...   a NAME that ends in k: "Remove Disconnected Pieces" off. steps: unsub=k, collapse=triangles, planar=degrees, tri=METHOD, smooth"""
import bpy, sys, time, os, numpy as np, math
A=sys.argv[sys.argv.index("--")+1:]; C=bpy.context; B=1.96                         # the markers' cube is 1.96 wide; the tool's cube is 2, the solid's cube is 2 as well
z=np.load(A[0]+".npz"); V=(z["V"].astype(float)-.5)*2; F=z["F"]
def mark(c,s): e=1e-4*s; return [(c,c,c),(c-e,c,c),(c,c-e,c),(c,c,c-e)]
m0,m1=mark(-B/2,-1),mark(B/2,1); n=len(V); tet=[(0,1,2),(0,2,3),(0,3,1),(1,3,2)]
me=bpy.data.meshes.new("s"); me.from_pydata([tuple(v) for v in V.tolist()]+m0+m1,[],[tuple(f) for f in F.tolist()]+[tuple(n+i for i in t) for t in tet]+[tuple(n+4+i for i in t) for t in tet])
def mod(me,t,**k):
    o=bpy.data.objects.new("o",me); C.scene.objects.link(o); m=o.modifiers.new("m",t); [setattr(m,a,b) for a,b in k.items()]; C.scene.update(); q=o.to_mesh(C.scene,True,"PREVIEW"); C.scene.objects.unlink(o); bpy.data.objects.remove(o); return q
def arr(q):
    V=np.zeros(3*len(q.vertices),np.float32); q.vertices.foreach_get("co",V); L=np.zeros(len(q.loops),np.int32); q.loops.foreach_get("vertex_index",L); s=np.zeros(len(q.polygons),np.int32); q.polygons.foreach_get("loop_total",s); return V.reshape(-1,3)/2+.5,L,s
KEEP={}
for c in A[1:]:
    p=c.split("+"); t=time.time(); D=p[0]
    if D not in KEEP: KEEP.clear(); mode,d=D.split("-"); KEEP[D]=mod(me,"REMESH",octree_depth=int(d),mode=mode.upper(),scale=B/2,**(dict(use_remove_disconnected=False) if A[0].endswith("k") else {}))
    q=KEEP[D]
    for s in p[1:]:
        k,_,v=s.partition("=")
        if k=="unsub": q=mod(q,"DECIMATE",decimate_type="UNSUBDIV",iterations=int(v))
        if k=="collapse": N=int(np.sum(arr(q)[2]-2)); q=mod(q,"DECIMATE",ratio=float(v)/N)
        if k=="planar": q=mod(q,"DECIMATE",decimate_type="DISSOLVE",angle_limit=math.radians(float(v)))
        if k=="tri": q=mod(q,"TRIANGULATE",quad_method=v)
        if k=="smooth": q=mod(q,"SMOOTH",factor=.5,iterations=5)
    v,L,s=arr(q); np.savez("%s@%s.npz"%(A[0],c),V=v,L=L,S=s); print("RESULT %-10s %-34s %8d faces: three corners %d, four %d, more %d | %d triangles | %.0fs"%(A[0],c,len(s),(s==3).sum(),(s==4).sum(),(s>4).sum(),(s-2).sum(),time.time()-t),flush=True)
