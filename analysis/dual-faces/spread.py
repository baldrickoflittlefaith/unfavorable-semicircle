"""Y2: chart 3's brightness read from each of the three places alone: how much does the count of faces move? First PYTHON -B spread.py WORK OLDWORK, then old.sh OLD spread.py"""
import sys, numpy as np
try: import bpy
except ImportError: bpy=None
if bpy is None:
    from points import fend; W,O=sys.argv[1:3]; T=fend(W)[2+2*29403:2+3*29403].reshape(99,99,3,3); A=np.load(O+"/chart3.npy"); o=[]
    for j,(a,b) in enumerate(((0,1),(1,1),(0,0))): P=A.copy(); P[a:a+99,b:b+99,2]=np.rint(T[:,:,j,2]); o.append(P)
    np.save(O+"/chart3-places.npy",np.array(o))
else:
    C=bpy.context
    for j,P in enumerate(np.load("chart3-places.npy")):
        me=bpy.data.meshes.new("c"); me.from_pydata([tuple(map(float,p/100)) for p in P.reshape(-1,3)],[],[(r*100+c,r*100+c+1,(r+1)*100+c+1,(r+1)*100+c) for r in range(99) for c in range(99)]); o=bpy.data.objects.new("o",me); C.scene.objects.link(o); m=o.modifiers.new("r","REMESH"); m.octree_depth=8; m.mode="SMOOTH"; m.scale=.9; C.scene.update(); q=o.to_mesh(C.scene,True,"PREVIEW")
        x=np.array([p.center[:] for p in q.polygons])*100; k=((x>np.array((127.69,127.44,98.19)))*[4,2,1]).sum(1); print("RESULT place",j+1,"alone:",len(x),"faces; by box",np.bincount(k,minlength=8).tolist(),"first five together",int((k<5).sum()))
