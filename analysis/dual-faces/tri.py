"""Which three corners does each Blender list for a square? Runs in the old Blender (old.sh OLD tri.py) and in bpy 4.2.23 (python tri.py).
Grid of 100 x 100 points, and one square; Triangulate modifier and operator."""
import bpy, bmesh, sys, itertools
old=bpy.app.version<(2,80,0); C=bpy.context
def link(me):
    o=bpy.data.objects.new("o",me); (C.scene.objects if old else C.collection.objects).link(o); return o
def out(o):
    if old: C.scene.update(); return o.to_mesh(C.scene,True,"PREVIEW")
    return bpy.data.meshes.new_from_object(o.evaluated_get(C.evaluated_depsgraph_get()))
def grid(n):
    bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=n if old else n-1,y_segments=n if old else n-1,size=1); me=bpy.data.meshes.new("g"); bm.to_mesh(me); return me
def tell(me,q,n,nm):
    F=[tuple(p.vertices) for p in me.polygons]; m=len(q); own=0; pat={}
    for i,f in enumerate(F[:m]):
        if set(f)<=set(q[i]): own+=1; k=tuple(q[i].index(v)+1 for v in f); pat[k]=pat.get(k,0)+1
    print("RESULT %-34s %6d faces from %d; first %d stand at their square's place: %d; corners of the square listed: %s"%(nm,len(F),m,m,own,pat))
Q0=[tuple(p.vertices) for p in grid(100).polygons]
def main():
    print("RESULT Blender",bpy.app.version_string)
    me=grid(100); q=[tuple(p.vertices) for p in me.polygons]; print("RESULT grid",len(me.vertices),"points; first squares",q[:2],"second row",q[99])
    for qm in ("BEAUTY","FIXED","FIXED_ALTERNATE","SHORTEST_DIAGONAL"):
        o=link(me); 
        m=o.modifiers.new("t","TRIANGULATE"); m.quad_method=("SHORTEST_DIAGONAL" if qm=="SHORTEST_DIAGONAL" else qm); tell(out(o),q,100,"modifier "+qm)
        b=bmesh.new(); b.from_mesh(me); num={"BEAUTY":0,"FIXED":1,"FIXED_ALTERNATE":2,"SHORTEST_DIAGONAL":3}[qm]; bmesh.ops.triangulate(b,faces=b.faces[:],quad_method=num if old else {"BEAUTY":"BEAUTY","FIXED":"FIXED","FIXED_ALTERNATE":"ALTERNATE","SHORTEST_DIAGONAL":"SHORT_EDGE"}[qm]); z=bpy.data.meshes.new("z"); b.to_mesh(z); tell(z,q,100,"operator "+qm)
    for r in (.5,.99,1.):
        o=link(me); m=o.modifiers.new("d","DECIMATE"); m.ratio=r; tell(out(o),q,100,"Decimate collapse, ratio %.2f"%r)
if __name__=="__main__": main()
