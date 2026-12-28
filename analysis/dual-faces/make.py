"""Made by us: a layered solid, Remesh, Triangulate, Solidify. The same file runs in the old Blender (old.sh OLD make.py old) and in bpy 4.2.23 (python make.py -- new, in OLD/work)."""
import bpy, sys, numpy as np
A=sys.argv[sys.argv.index("--")+1:]; tag=A[0]; old=bpy.app.version<(2,80,0); C=bpy.context
def link(me): o=bpy.data.objects.new("o",me); (C.scene.objects if old else C.collection.objects).link(o); return o
def mod(me,*ms):
    o=link(me)
    for t,k in ms:
        m=o.modifiers.new("m",t); [setattr(m,a,b) for a,b in k.items()]
    if old: C.scene.update(); return o.to_mesh(C.scene,True,"PREVIEW")
    return bpy.data.meshes.new_from_object(o.evaluated_get(C.evaluated_depsgraph_get()))
def arr(me): V=np.array([v.co[:] for v in me.vertices],np.float32); return V,[tuple(p.vertices) for p in me.polygons]
def solid():
    r=np.random.RandomState(4); V=[]; F=[]
    for i in range(18):
        big=i<3; n=60; R=(85 if big else r.uniform(12,40)); c=(r.uniform(-20,20),r.uniform(-20,20)) if big else (r.uniform(-75,75),r.uniform(-75,75)); t=np.arange(n)*2*np.pi/n; q=1+.12*np.sin(3*t+i)+.07*np.sin(7*t+2*i)+r.normal(0,.03,n); x=c[0]+R*q*np.cos(t); y=c[1]+R*q*np.sin(t)
        z0=(12.3,34.1,55.7,81.2)[i%4]+r.uniform(0,1); z1=z0+r.uniform(12,36); a=len(V); V+=[(x[k],y[k],z0) for k in range(n)]+[(x[k],y[k],z1) for k in range(n)]; F+=[tuple(range(a+n-1,a-1,-1)),tuple(range(a+n,a+2*n))]+[(a+k,a+(k+1)%n,a+n+(k+1)%n,a+n+k) for k in range(n)]
    V=np.array(V); V=(V-(V.min(0)+V.max(0))/2)/(V.max(0)-V.min(0))*np.array([226,220,117.])/100; me=bpy.data.meshes.new("s"); me.from_pydata([tuple(map(float,v)) for v in V],[],F); return me
def main():
    me=solid(); print("RESULT",bpy.app.version_string,"input",len(me.vertices),"points",len(me.polygons),"faces")
    for D,mode in ((5,"BLOCKS"),(5,"SMOOTH"),(5,"SHARP"),(7,"BLOCKS"),(7,"SMOOTH"),(7,"SHARP"),(8,"SMOOTH"),(9,"SMOOTH")):
        q=mod(me,("REMESH",dict(octree_depth=D,mode=mode,scale=.9))); V,F=arr(q); T=mod(q,("TRIANGULATE",{})) if D<9 else None; k=dict(V=V,F=np.array(F,np.int32))
        if T: k["T"]=np.array([tuple(p.vertices) for p in T.polygons],np.int32)
        np.savez("%s-remesh-%d-%s.npz"%(tag,D,mode),**k); print("RESULT Remesh depth",D,mode,len(V),"points",len(F),"faces",flush=True)
    q=mod(me,("REMESH",dict(octree_depth=4,mode="SMOOTH",scale=.9))); V,F=arr(q); op=bpy.data.meshes.new("open"); op.from_pydata([tuple(map(float,v)) for v in V],[],F[:len(F)//2])
    for nm,m in (("closed",q),("open",op)):
        for off in (-1.,0.,1.): X=mod(m,("SOLIDIFY",dict(thickness=.03,offset=off))); V,F=arr(X); np.savez("%s-solidify-%s-%d.npz"%(tag,nm,off),V=V,F=np.array([f+(-1,)*(4-len(f)) for f in F],np.int32)); print("RESULT Solidify",nm,off,len(F),"faces")
    P=bpy.data.meshes.new("p"); P.from_pydata([(-1,-1,0),(1,-1,0),(-1,1,0),(1,1,0)],[],[(0,1,3,2)]); C3=[(-1,-1,-1),(-1,-1,1),(-1,1,-1),(-1,1,1),(1,-1,-1),(1,-1,1),(1,1,-1),(1,1,1)]
    K=bpy.data.meshes.new("c"); K.from_pydata(C3,[],[(0,1,3,2),(2,3,7,6),(6,7,5,4),(4,5,1,0),(2,6,4,0),(7,3,1,5)])
    for nm,m,l in (("square",P,5),("cube",K,3),("square1",P,1)): V,F=arr(mod(m,("SUBSURF",dict(levels=l)))); np.savez("%s-subsurf-%s-%d.npz"%(tag,nm,l),V=V,F=np.array(F,np.int32)); print("RESULT Subdivision",nm,l,len(F),"faces")
if __name__=="__main__": main()
