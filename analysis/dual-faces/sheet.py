"""X1: FEND's chart 3 as a mesh, through the old Blender's Remesh. old.sh OLD sheet.py   (reads /w/chart3.npy, written by sheet_in.py)"""
import bpy, numpy as np
C=bpy.context; P=np.load("chart3.npy"); me=bpy.data.meshes.new("c"); me.from_pydata([tuple(map(float,p/100)) for p in P.reshape(-1,3)],[],[(r*100+c,r*100+c+1,(r+1)*100+c+1,(r+1)*100+c) for r in range(99) for c in range(99)])
for D,mode in ((7,"SMOOTH"),(8,"SMOOTH"),(9,"SMOOTH"),(8,"SHARP"),(9,"SHARP"),(9,"BLOCKS")):
    o=bpy.data.objects.new("o",me); C.scene.objects.link(o); m=o.modifiers.new("r","REMESH"); m.octree_depth=D; m.mode=mode; m.scale=.9; C.scene.update(); q=o.to_mesh(C.scene,True,"PREVIEW")
    V=np.zeros(3*len(q.vertices),np.float32); q.vertices.foreach_get("co",V); F=np.zeros(len(q.loops),np.int32); q.loops.foreach_get("vertex_index",F); np.savez("sheet-%d-%s.npz"%(D,mode),V=V.reshape(-1,3)*100,F=F.reshape(-1,4)); print("RESULT",D,mode,m.use_remove_disconnected,len(V)//3,"points",len(F)//4,"faces",flush=True)
