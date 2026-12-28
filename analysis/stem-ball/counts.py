"""Remesh of the object at every stage of thickening: numbers of faces against STEM's; control lists.   nice BLENDER_PYTHON -B analysis/stem-ball/counts.py WORK > analysis/stem-ball/counts.txt"""
import sys; sys.path[:0]=["analysis/stem-ball","analysis/stem-blender"]; from model import *
def remesh(P,F,mode,depth,scale,ts):
    me=bpy.data.meshes.new("p"); me.from_pydata(P,[],F); ob=bpy.data.objects.new("p",me); bpy.context.collection.objects.link(ob)
    for t in ts: m=ob.modifiers.new("s","SOLIDIFY"); m.thickness=t; m.offset=-1
    m=ob.modifiers.new("r","REMESH"); m.mode=mode; m.octree_depth=depth; m.scale=scale; e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); g=e.to_mesh(); c=np.array([p.center[:] for p in g.polygons]); e.to_mesh_clear(); bpy.data.objects.remove(ob); bpy.data.meshes.remove(me); return c
C=subdivide(*CUBE,3); n=0; hit=[]
for nm,Q in (("half",C[C[:,:,2].mean(1)<0]),("whole",C)):
    P,F=mesh_of(Q)
    for s in range(7):
        for t in np.arange(1.30,1.501,.02) if s else (1.4,):
            for sc in (.9,.99):
                for d in (4,5,6,7) if s<5 else (4,5,6):
                    k=len(remesh(P,F,"BLOCKS",d,sc,[t]*s)); n+=1; hit+=[(w,k,nm,s,round(float(t),2),sc,d) for w in (19984,19824,9042) if abs(k-w)<=60]
print("settings",n,"; within 60 of 19,984, 19,824 or 9,042 (wanted, found, start, thickenings, thickness, scale, depth):",hit)
P,F=mesh_of(C[C[:,:,2].mean(1)<0])
for d in (5,6): np.save(W+f"/ctl{d}.npy",remesh(P,F,"SMOOTH",d,.9,[1.4]*4))
