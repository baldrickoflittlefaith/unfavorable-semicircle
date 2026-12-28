"""Runs the real Blender (bpy). Writes the points of every output, in the order Blender gives them. Usage: python blend.py WORKDIR SHAPE(0-3) [main | locus]"""
import sys,os,time,struct,contextlib; import numpy as np, bpy, bmesh
from mathutils.bvhtree import BVHTree
W,si,part=sys.argv[1],int(sys.argv[2]),sys.argv[3]; MODES=("BLOCKS","SMOOTH","SHARP"); NP=262144
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
@contextlib.contextmanager
def quiet():
    sys.stdout.flush(); o=os.dup(1); n=os.open(os.devnull,os.O_WRONLY); os.dup2(n,1)
    try: yield
    finally: os.dup2(o,1); os.close(n); os.close(o)
def mesh(name,V,F):
    m=bpy.data.meshes.new(name); m.vertices.add(len(V)); m.vertices.foreach_set("co",V.astype(np.float32).ravel()); m.loops.add(F.size); m.loops.foreach_set("vertex_index",F.astype(np.int32).ravel())
    m.polygons.add(len(F)); m.polygons.foreach_set("loop_start",np.arange(len(F),dtype=np.int32)*F.shape[1]); m.update(calc_edges=True); return m
def obj(m): o=bpy.data.objects.new(m.name,m); sc.collection.objects.link(o); bpy.context.view_layer.objects.active=o; o.select_set(True); return o
def drop(*os_):
    for o in os_:
        m=o.data; bpy.data.objects.remove(o,do_unlink=True)
        if m and m.users==0: bpy.data.meshes.remove(m)
def rem(o,D,mode): m=o.modifiers.new("Remesh","REMESH"); m.mode=mode; m.octree_depth=D; m.scale=.9; return m       # Remove Disconnected and Threshold left as Blender sets them
def read(m):
    V=np.empty(len(m.vertices)*3,np.float32); m.vertices.foreach_get("co",V); s=np.empty(len(m.polygons),np.int32); m.polygons.foreach_get("loop_total",s); L=np.empty(len(m.loops),np.int32); m.loops.foreach_get("vertex_index",L)
    return V.reshape(-1,3),(L.reshape(-1,4) if len(s) and (s==4).all() else (L,s))
def result(o): dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); m=e.to_mesh(); r=read(m); e.to_mesh_clear(); return r
def real(o): return bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))              # = Apply
def centres(V,F):
    if isinstance(F,np.ndarray): return V[F].mean(1)
    L,s=F; k=np.repeat(np.arange(len(s)),s); return np.stack([np.bincount(k,V[L,a]) for a in range(3)],1)/s[:,None]
def particles(o,kind,random=True,frm="FACE",n=NP):
    """a particle system placed after Remesh, as one would add it"""
    md=o.modifiers.new("p","PARTICLE_SYSTEM"); ps=o.particle_systems[-1]; st=ps.settings; st.type=kind; st.count=n; st.emit_from=frm; st.use_modifier_stack=True; st.use_emit_random=random; st.distribution="JIT" if kind=="EMITTER" else "RAND"
    if kind=="EMITTER": st.frame_start=st.frame_end=1; st.lifetime=50; st.physics_type="NO"; sc.frame_set(1); sc.frame_set(2)
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); q=e.particle_systems[-1].particles
    if kind=="HAIR": P=np.array([tuple(h.hair_keys[0].co) for h in q],np.float32)
    else: P=np.empty(len(q)*3,np.float32); q.foreach_get("location",P); P=P.reshape(-1,3)
    o.modifiers.remove(md); bpy.data.particles.remove(st); return P
def nodes(o,poisson,dens):
    t=bpy.data.node_groups.new("d","GeometryNodeTree"); t.interface.new_socket("Geometry",in_out="INPUT",socket_type="NodeSocketGeometry"); t.interface.new_socket("Geometry",in_out="OUTPUT",socket_type="NodeSocketGeometry")
    a,b=t.nodes.new("NodeGroupInput"),t.nodes.new("NodeGroupOutput"); d=t.nodes.new("GeometryNodeDistributePointsOnFaces"); v=t.nodes.new("GeometryNodePointsToVertices")
    if poisson: d.distribute_method="POISSON"; d.inputs["Density Max"].default_value=dens; d.inputs["Distance Min"].default_value=.7/dens**.5
    else: d.inputs["Density"].default_value=dens
    t.links.new(a.outputs[0],d.inputs["Mesh"]); t.links.new(d.outputs["Points"],v.inputs[0]); t.links.new(v.outputs[0],b.inputs[0]); m=o.modifiers.new("n","NODES"); m.node_group=t; P=result(o)[0]; o.modifiers.remove(m); bpy.data.node_groups.remove(t); return P
def files(o):
    out={}; p=W+"/x%d"%si
    with quiet():
        bpy.ops.wm.obj_export(filepath=p+".obj",export_selected_objects=True,forward_axis="Y",up_axis="Z",export_materials=False,export_uv=False,export_normals=False)
        bpy.ops.wm.ply_export(filepath=p+".ply",export_selected_objects=True,forward_axis="Y",up_axis="Z",ascii_format=True,export_uv=False,export_colors="NONE")
        bpy.ops.wm.stl_export(filepath=p+".stl",export_selected_objects=True,forward_axis="Y",up_axis="Z",ascii_format=False)
    out["file OBJ"]=np.array([l.split()[1:4] for l in open(p+".obj") if l.startswith("v ")],np.float32); f=open(p+".ply"); n=0
    for l in f:
        if l.startswith("element vertex"): n=int(l.split()[2])
        if l.startswith("end_header"): break
    out["file PLY"]=np.array([next(f).split()[:3] for _ in range(n)],np.float32); b=open(p+".stl","rb").read(); k=struct.unpack("<I",b[80:84])[0]
    out["file STL"]=np.frombuffer(b[84:],np.dtype([("n","<f4",3),("v","<f4",(3,3)),("a","<u2")]),k)["v"].reshape(-1,3).copy(); [os.remove(p+x) for x in (".obj",".ply",".stl")]; return out
def baked(o):
    """each point's place baked into a 512 x 512 picture, Lightmap Pack, read row by row from the bottom"""
    m=o.data; m.uv_layers.new(name="u"); mat=bpy.data.materials.new("m"); mat.use_nodes=True; t=mat.node_tree; t.nodes.clear(); g=t.nodes.new("ShaderNodeNewGeometry"); e=t.nodes.new("ShaderNodeEmission"); u=t.nodes.new("ShaderNodeOutputMaterial"); add=t.nodes.new("ShaderNodeVectorMath"); add.inputs[1].default_value=(5,5,5)
    t.links.new(g.outputs["Position"],add.inputs[0]); t.links.new(add.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],u.inputs[0]); im=bpy.data.images.new("i",512,512,float_buffer=True,is_data=True); n=t.nodes.new("ShaderNodeTexImage"); n.image=im; t.nodes.active=n; m.materials.append(mat)
    with quiet():
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.lightmap_pack(PREF_CONTEXT="ALL_FACES",PREF_PACK_IN_ONE=True,PREF_NEW_UVLAYER=False,PREF_BOX_DIV=12,PREF_MARGIN_DIV=.1); bpy.ops.object.mode_set(mode="OBJECT")
        sc.render.engine="CYCLES"; sc.cycles.device="CPU"; sc.cycles.samples=1; sc.render.threads_mode="FIXED"; sc.render.threads=1; bpy.ops.object.bake(type="EMIT",margin=0)
    P=np.empty(512*512*4,np.float32); im.pixels.foreach_get(P); P=P.reshape(-1,4)[:,:3]; bpy.data.images.remove(im); return P[(P>1).all(1)]-5
Z=np.load("%s/in%d.npz"%(W,si)); src=mesh("in",Z["V"],Z["F"]); lo,hi=Z["V"].min(0).astype(float),Z["V"].max(0).astype(float); side=(hi-lo).max()/.9; org=(lo+hi)/2-side/2
def area(V,F): T=V[F]; return float((np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)+np.linalg.norm(np.cross(T[:,2]-T[:,0],T[:,3]-T[:,0]),axis=1)).sum()/2)
def save(name,V,F,out,box=(org,side)): np.savez("%s/%s.npz"%(W,name),V=V,F=F if isinstance(F,np.ndarray) else np.zeros((0,4),int),org=box[0],side=box[1],**{"o:"+k:v for k,v in out.items()})
if part=="main":
    T=Z["F"][:,[0,1,2,0,2,3]].reshape(-1,3); bv=BVHTree.FromPolygons([tuple(map(float,v)) for v in Z["V"]],T.tolist(),all_triangles=True)
    for D in (5,6,7):
        n=2**D; S=np.zeros((n+1,)*3,bool); bad=0                      # inside or outside at every corner of the grid, by rays through the same mesh
        for a in range(n+1):
            for b in range(n+1):
                x,y=org[0]+a*side/n,org[1]+b*side/n; z=org[2]-1; h=[]
                while True:
                    c=bv.ray_cast((x,y,z),(0,0,1))
                    if c[0] is None: break
                    h.append(c[0].z); z=c[0].z+1e-6
                bad+=len(h)%2; S[a,b]=np.searchsorted(np.array(h),org[2]+np.arange(n+1)*side/n)%2==1 if h else False
        np.savez_compressed("%s/sign%d_%d.npz"%(W,si,D),S=S); print("shape",si,"depth",D,"rays with an odd count:",bad,flush=True)
        for mode in MODES:
            t=time.time(); o=obj(src); rem(o,D,mode); V,F=result(o); out={"corners as kept":V,"face centres":centres(V,F)}; assert isinstance(F,np.ndarray)
            out["particles, Random ticked"]=particles(o,"EMITTER"); out["particles, Random off"]=particles(o,"EMITTER",False); out["particles from inside, Random off"]=particles(o,"EMITTER",False,"VOLUME"); out["hair"]=particles(o,"HAIR",True,"FACE",100000)
            d=NP/area(V,F); out["Distribute Points, random"]=nodes(o,False,d); out["Distribute Points, Poisson"]=nodes(o,True,d); out.update(files(o))
            s=o.modifiers.new("s","SUBSURF"); s.levels=1; V2,F2=result(o); out["Subdivision 1, corners"]=V2; out["Subdivision 1, face centres"]=centres(V2,F2); out["Subdivision 1, 2016 PLY rule, smooth"]=V2[F2.ravel()[np.sort(np.unique(F2.ravel(),return_index=True)[1])]]; out["Subdivision 1, 2016 STL rule"]=V2[F2[:,[0,1,2,2,3,0]]].reshape(-1,3); drop(o) if False else bpy.data.objects.remove(o,do_unlink=True)
            r=obj(mesh("r",V,F)); r.instance_type="FACES"; k=obj(mesh("k",np.array([[0,0,0],[.001,0,0],[0,.001,0]]),np.array([[0,1,2]]))); k.parent=r; out["a copy on every face"]=np.array([tuple(i.matrix_world.translation) for i in bpy.context.evaluated_depsgraph_get().object_instances if i.is_instance],np.float32); drop(k); r.instance_type="NONE"
            bpy.ops.object.select_all(action="DESELECT"); r.select_set(True); bpy.context.view_layer.objects.active=r
            try: out["position picture, 512 x 512"]=baked(r)
            except Exception as e: print("bake failed:",str(e)[:300])
            drop(r); save("s%d_d%d_%s"%(si,D,mode),V,F,out); print("shape",si,"depth",D,mode,len(V),"corners",len(F),"faces, %.0f s"%(time.time()-t),{k:len(v) for k,v in out.items()},flush=True)
else:
    def pts(o,V,F,extra=()):
        out={"corners as kept":V,"face centres":centres(V,F),"points on faces":particles(o,"EMITTER",False)}
        if isinstance(F,np.ndarray): out["flat PLY (corners of each face)"]=V[F].reshape(-1,3)
        return out
    def chain(name,data,*mods,more=None):
        t=time.time(); o=obj(data)
        for k in mods:
            if k[0]=="R": rem(o,k[1],k[2])
            if k[0]=="W": m=o.modifiers.new("w","WIREFRAME"); m.use_replace=True; m.thickness=k[1] if len(k)>1 else m.thickness
            if k[0]=="S": m=o.modifiers.new("s","SUBSURF"); m.levels=k[1]
        V,F=result(o); out=pts(o,V,F) if len(V) else {}
        if more: out.update(more(o,V,F))
        bpy.data.objects.remove(o,do_unlink=True); save("L%d_%s"%(si,name),V,F,out); print("shape",si,name,len(V),"corners",len(F) if isinstance(F,np.ndarray) else len(F[1]),"faces, %.0f s"%(time.time()-t),flush=True)
    def inside(o,V,F): return {"points from inside":particles(o,"EMITTER",False,"VOLUME")}
    def copies(o,V,F):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=.35*side/32); c=bpy.data.meshes.new("c"); bm.to_mesh(c); bm.free(); C=read(c)[0]; bm=None
        r=obj(mesh("r",V,F)); r.instance_type="VERTS"; k=obj(c); k.parent=r; P=np.concatenate([C@np.array(i.matrix_world)[:3,:3].T+np.array(i.matrix_world)[:3,3] for i in bpy.context.evaluated_depsgraph_get().object_instances if i.is_instance]); drop(k,r); return {"small ball (%d corners) on every corner"%len(C):P}
    broken=mesh("broken",Z["V"],Z["F"][np.random.default_rng(0).random(len(Z["F"]))>1/3]) if si<3 else None
    for m in MODES: chain("depth 5 "+m,src,("R",5,m),more=inside if m!="SMOOTH" else lambda o,V,F:{**inside(o,V,F),**copies(o,V,F)}); chain("depth 7 "+m,src,("R",7,m))
    if si<3:
        for m in ("BLOCKS","SMOOTH"):
            chain("depth 5 %s, depth 7 BLOCKS"%m,src,("R",5,m),("R",7,"BLOCKS")); chain("depth 5 %s, depth 7 SMOOTH"%m,src,("R",5,m),("R",7,"SMOOTH")); chain("depth 5 %s, Wireframe"%m,src,("R",5,m),("W",)); chain("depth 5 %s, Wireframe, depth 7 SMOOTH"%m,src,("R",5,m),("W",),("R",7,"SMOOTH")); chain("depth 5 %s, Subdivision 3"%m,src,("R",5,m),("S",3))
        chain("broken input, depth 7 SMOOTH",broken,("R",7,"SMOOTH"))
    if si==3:
        for m in ("BLOCKS","SMOOTH"): chain("depth 5 BLOCKS, depth 7 "+m,src,("R",5,"BLOCKS"),("R",7,m))      # third addition
