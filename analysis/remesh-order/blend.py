"""One run of the real Blender's Remesh. BLENDER_PYTHON -B analysis/remesh-order/blend.py IN.npz OUT.npz MODE DEPTH SCALE     IN: V, F (four-cornered or three-cornered faces)
Writes the faces' corners in the list's order, in boxes from the cube's corner; and the cube."""
import sys, numpy as np, bpy
a,b,mode,D,sc=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),float(sys.argv[5]); Z=np.load(a); V,F=Z["V"].astype(np.float32),Z["F"].astype(np.int32)
m=bpy.data.meshes.new("i"); m.vertices.add(len(V)); m.vertices.foreach_set("co",V.ravel()); m.loops.add(F.size); m.loops.foreach_set("vertex_index",F.ravel()); m.polygons.add(len(F)); m.polygons.foreach_set("loop_start",np.arange(len(F),dtype=np.int32)*F.shape[1]); m.update(calc_edges=True)
o=bpy.data.objects.new("i",m); bpy.context.collection.objects.link(o); r=o.modifiers.new("r","REMESH"); r.mode=mode; r.octree_depth=D; r.scale=sc; r.use_remove_disconnected=False
g=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); v=np.empty(len(g.vertices)*3,np.float32); g.vertices.foreach_get("co",v); q=np.empty(len(g.loops),np.int32); g.loops.foreach_get("vertex_index",q); v=v.reshape(-1,3); q=q.reshape(-1,4)
lo,hi=V.min(0).astype(float),V.max(0).astype(float); s=(hi-lo).max()/sc; c=(lo+hi)/2-s/2; np.savez(b,P=((v[q]-c)/s*2**D).astype(np.float32),org=c,side=s); print("Blender",bpy.app.version_string,mode,"depth",D,"scale",sc,"|",len(v),"corners",len(q),"faces")
