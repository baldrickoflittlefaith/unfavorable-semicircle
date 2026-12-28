"""The same thickenings done with the editor's own operators instead of the modifier.   nice BLENDER_PYTHON -B analysis/stem-ball/editor.py WORK 0 (to 7, one process each) >> analysis/stem-ball/editor.txt"""
import sys; sys.path[:0]=["analysis/stem-blender","analysis/stem-ball"]; from model import *; from data import turn
import bmesh; D=np.load(W+"/ball8.npy").mean((0,2)); bpy.context.preferences.edit.use_global_undo=False
def miss(m): f,_=turn(D,m); return float(np.sqrt(((f(m)-D)**2).sum(1).mean()))
C=subdivide(*CUBE,3); P,F=mesh_of(C[C[:,:,2].mean(1)<0]); want=solid(P,F,[1.41]*4).mean(1)
def run(op,t,steps=4,all_=True):
    me=bpy.data.meshes.new("e"); me.from_pydata(P,[],F); ob=bpy.data.objects.new("e",me); bpy.context.collection.objects.link(ob); bpy.context.view_layer.objects.active=ob; ob.select_set(True); bpy.context.tool_settings.mesh_select_mode=(False,False,True); bpy.ops.object.mode_set(mode="EDIT"); n=[]
    for k in range(steps):
        if all_ or k==0: bpy.ops.mesh.select_all(action="SELECT")
        if op=="solidify": bpy.ops.mesh.solidify(thickness=t)
        else: bpy.ops.mesh.extrude_region_shrink_fatten(TRANSFORM_OT_shrink_fatten=dict(value=t))
        bpy.ops.object.mode_set(mode="OBJECT"); n.append(len(me.polygons)); bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.object.mode_set(mode="OBJECT"); c=np.array([p.center[:] for p in me.polygons]); bpy.data.objects.remove(ob); bpy.data.meshes.remove(me); return n,c
op,t,all_=[(o,t,a) for o in ("solidify","extrude along normals") for a in (True,False) for t in (1.41,-1.41)][int(sys.argv[2])]
if sys.argv[2]=="0": print("Blender",bpy.app.version_string,"; modifier: miss",round(miss(want),3))
n,c=run(op,t,4,all_); print(op,"| everything selected each time" if all_ else "| selection left as the operator leaves it","| amount",t,"| faces after each step",n,"| miss" if len(c)==3328 else "",round(miss(c),3) if len(c)==3328 else "",flush=True)
