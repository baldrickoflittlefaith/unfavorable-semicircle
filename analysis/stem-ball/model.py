"""Half of a cube subdivided three times, thickened four times by the Solidify modifier of the real Blender. Lists of 3,328 faces for test.py.
ulimit -v 4000000; nice BLENDER_PYTHON -B analysis/stem-ball/model.py WORK > analysis/stem-ball/model.txt"""
import sys; sys.path.insert(0,"analysis/stem-blender"); import bpy; from shapes import *
W=sys.argv[1]
def mesh_of(Q):
    I={};P=[];F=[]
    for q in Q:
        f=[]
        for p in q:
            k=tuple(np.round(p,7))
            if k not in I: I[k]=len(P); P.append(tuple(map(float,p)))
            f.append(I[k])
        F.append(f)
    return P,F
def solid(P,F,ts,offset=-1.):
    me=bpy.data.meshes.new("p"); me.from_pydata(P,[],F); ob=bpy.data.objects.new("p",me); bpy.context.collection.objects.link(ob)
    for t in ts: m=ob.modifiers.new("s","SOLIDIFY"); m.thickness=t; m.offset=offset
    e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); g=e.to_mesh(); V=np.array([v.co[:] for v in g.vertices]); G=np.array([list(p.vertices) for p in g.polygons]); e.to_mesh_clear(); bpy.data.objects.remove(ob); bpy.data.meshes.remove(me); return V[G]
def cube42():
    me=bpy.data.meshes.new("c"); me.from_pydata([tuple(map(float,v)) for v in CUBE[0]],[],CUBE[1]); ob=bpy.data.objects.new("c",me); bpy.context.collection.objects.link(ob); m=ob.modifiers.new("s","SUBSURF"); m.levels=3; m.use_limit_surface=False
    e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); g=e.to_mesh(); q=np.array([[g.vertices[v].co[:] for v in p.vertices] for p in g.polygons]); e.to_mesh_clear(); bpy.data.objects.remove(ob); return q
if __name__=="__main__":
    print("Blender",bpy.app.version_string); C=subdivide(*CUBE,3); o={}; half=lambda Q,a,s: Q[Q[:,:,a].mean(1)*s>0]
    for t in np.arange(1.30,1.5001,.01): o[f"H {t:.2f}"]=solid(*mesh_of(half(C,2,-1)),[t]*4)
    T=np.arange(.2,3.01,.1)
    for a in range(3):
        for s in (-1,1):
            if (a,s)!=(2,-1):
                for t in T: o[f"other half {'xyz'[a]}{'+' if s>0 else '-'}|{t:.1f}"]=solid(*mesh_of(half(C,a,s)),[t]*4)
    R=cube42()
    for t in T: o[f"4.2 order|{t:.1f}"]=solid(*mesh_of(half(R,2,-1)),[t]*4)
    for off in (0.,1.):
        for t in T: o[f"offset {off:.0f}|{t:.1f}"]=solid(*mesh_of(half(C,2,-1)),[t]*4,off)
    P,F=mesh_of(half(C,2,-1))
    for t in T: o[f"faces turned over|{t:.1f}"]=solid(P,[f[::-1] for f in F],[t]*4)
    print("faces after 0 to 5 thickenings:",[len(solid(P,F,[1.4]*k)) for k in range(6)]); print("lists made",len(o),"with",{len(v) for v in o.values()},"faces"); np.savez_compressed(W+"/lists.npz",**o)
