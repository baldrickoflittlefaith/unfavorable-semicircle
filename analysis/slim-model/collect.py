"""Builds the collection of solids. usage: collect.py OUT.pkl UNREAL_POINTS.pkl OCTREE_SOURCE_DIR DOWNLOAD_DIR     Files are read as data only. Prints one line per model to collection.tsv."""
import sys,glob,pickle,hashlib,re,base64,json,collections; sys.path.insert(0,"analysis/slim-model"); from lib import *
out,unreal,src,dl=sys.argv[1:5]; S=[]; KEEP=[]; seen={}; C=collections.Counter(); L=open("analysis/slim-model/collection.tsv","w"); L.write("collection\tmodel\tresult\tpoints\ttriangles\n")
def say(g,n,r,p=0,t=0): L.write(f"{g}\t{n}\t{r}\t{p}\t{t}\n"); C[(g,r.split(":")[0].split(" of ")[0])]+=1
def add(g,n,V,F):
    if V is None: say(g,n,F); return
    if len(F)<4 or len(V)<4 or not np.isfinite(V).all(): say(g,n,"too simple",len(V),len(F)); return
    h=hashlib.md5(np.round((V-V.min(0))/max(np.ptp(V,0).max(),1e-9),4).tobytes()).hexdigest()
    if h in seen: say(g,n,"copy of "+seen[h],len(V),len(F)); return
    try: s=solids(g+"/"+n,V,F)
    except Exception as x: say(g,n,"not turned into a solid: "+type(x).__name__,len(V),len(F)); return
    if not s: say(g,n,"no volume",len(V),len(F)); return
    seen[h]=g+"/"+n; S.extend(s); say(g,n,"used",len(V),len(F))
    if int(h[:6],16)%25==0 and s[0]["fill"]=="parity" and len(F)<400000: KEEP.append((g+"/"+n,V,F))
def pts(g,n,P):
    s=solid_points(g+"/"+n,np.asarray(P,float))
    if s: S.extend(s); say(g,n,"used as points",len(P))
    else: say(g,n,"no volume",len(P))
# Blender's own shapes
t=open(src+"/v2.79b-bmo_primitive.c",encoding="latin1").read()
def table(n,k): b=t[t.index(n):]; b=b[b.index("= {")+3:b.index("};")]; return np.array(re.findall(r"-?\d+",b),int).reshape(-1,k)
v=table("monkeyv[271][3]",3); f=table("monkeyf[250][4]",4); V=np.stack([(v[:,0]+127)/128,v[:,2]/-128,v[:,1]/128],1); f=f+np.arange(250)[:,None]-4; W=V*[-1,1,1]; Q=[list(dict.fromkeys(x)) for x in f.tolist()]; add("blender","monkey (table of v2.79b)",np.r_[V,W],np.r_[tris(Q),tris([[a+271 for a in x[::-1]] for x in Q])])
def turned(pr,n=32):      # outline (radius, height) turned round the axis
    a=np.arange(n)*2*np.pi/n; V=np.concatenate([np.c_[r*np.cos(a),r*np.sin(a),np.full(n,z)] for r,z in pr]); F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(pr)-1) for j in range(n)]; return V,tris(F)
u=np.linspace(0,np.pi,17)
for n,p in (("cube",None),("UV sphere",np.c_[np.sin(u),-np.cos(u)]),("cylinder",[(0,-1),(1,-1),(1,1),(0,1)]),("cone",[(0,-1),(1,-1),(0,1)]),("torus",np.c_[1+.25*np.cos(2*u),.25*np.sin(2*u)])):
    if p is None: V=np.array(list(itertools.product((-1,1),repeat=3)),float); F=tris([(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
    else: V,F=turned(p)
    add("blender",n+" (made by formula)",V,F)
# shapes of this project
b64=lambda s,d:np.frombuffer(base64.b64decode(s),d)
def parts(p): return [(str(q["name"]),b64(q["points"],"<i2").reshape(-1,3).astype(float),b64(q["faces"],"<u2" if len(q["points"])//8<=65536 else "<u4").reshape(-1,4).astype(int) if "faces" in q else None) for q in json.load(open(p))["parts"] if "points" in q]
A="analysis/"
def surf(n,P): o=np.cumsum([0]+[len(x[1]) for x in P[:-1]]); add("project",n,np.concatenate([x[1] for x in P]),np.concatenate([tris((x[2]+k).tolist()) for x,k in zip(P,o)]))
c=parts(A+"shape-tools/cullet-surface.model.json"); surf("CULLET",c)
for x in c: surf("CULLET, "+x[0],[x])
p=parts(A+"point-page/point-surface.model.json"); surf("POINT",[p[1]])
for n,f,k in (("DUAL","turnable/dual-parts",range(18)),("BREADTH, inner ball","turnable/breadth-parts",[0]),("BREADTH, middle ball","turnable/breadth-parts",[1]),("BREADTH, outer ball","turnable/breadth-parts",[2]),("BREADTH, balls and discs","turnable/breadth-parts",range(6)),("FEND","dual-faces/fend-complete",[0,1]),("STEM, ball","stem-page/stem-parts",[0,1,2,3,4]),("STEM, lump","stem-page/stem-parts",[5]),("STEM, average","3d-page/stem-turned-back",[3]),("LOCUS, piece 0","locus-page/locus-piece",[0]),("LOCUS, piece 1","locus-page/locus-piece",[1])):
    q=parts(A+f+".model.json"); pts("project",n,np.concatenate([q[i][1] for i in k if i<len(q)]))
for i,x in enumerate(parts(A+"turnable/dual-parts.model.json")[:18]): pts("project",f"DUAL, piece {i+1}",x[1])
q=np.fromfile("viewer/composites/one-offs/diagonal.rgb",np.uint8).reshape(-1,3).astype(float); add("project","DIAGONAL, threes as triangles",q[:len(q)//3*3],np.arange(len(q)//3*3).reshape(-1,3)); pts("project","DIAGONAL, points",q)
# downloaded files
for d in sorted(glob.glob(dl+"/*/*/*")):
    g=d.split("/")[-3]
    for n,V,F in models(d): add(g,n if g not in("cgal","three.js","assimp") else n,V,F)
have={l.split("\t")[1] for l in open("analysis/slim-model/downloads-files.tsv") if "failed" not in l}; addr={l.split("\t")[3].strip():l.split("\t")[0] for l in open("analysis/unreal/famous-files.tsv") if l.count("\t")==3}
for n,P in pickle.load(open(unreal,"rb")):
    g,r=n.split("/",1)
    if g.startswith("famous") and addr.get(r.split("!")[0]) in have: say("earlier-test",r,"read above with its triangles"); continue
    pts("earlier-test-public-collections" if g.startswith("famous") else "unreal-projects",r,P)
pickle.dump(S,open(out,"wb")); pickle.dump(KEEP,open(out+".keep","wb")); print(len(S),"solids of",len({s["name"] for s in S}),"models"); [print("  ",*k,v) for k,v in sorted(C.items())]
