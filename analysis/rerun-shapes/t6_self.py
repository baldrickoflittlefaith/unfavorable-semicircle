"""Test 6, control: this project's shapes read rightly ('<u2', not '<i2' as in slim-model/collect.py), as entries for the search.   $P $R/t6_self.py > $R/t6_self.txt"""
import sys,json,base64; sys.argv=["t6_models.py","none"]; exec(open("analysis/rerun-shapes/t6_models.py").read())
b64=lambda s,d:np.frombuffer(base64.b64decode(s),d); S=[]
def parts(p): return [(q["name"],b64(q["points"],"<u2").reshape(-1,3).astype(float),b64(q["faces"],"<u2" if len(q["points"])//8<=65536 else "<u4").reshape(-1,4).astype(int) if "faces" in q else None) for q in json.load(open("analysis/"+p+".model.json"))["parts"] if "points" in q]
def surf(n,P): o=np.cumsum([0]+[len(x[1]) for x in P[:-1]]); S.extend(solids(n,np.concatenate([x[1] for x in P]),np.concatenate([tris((x[2]+k).tolist()) for x,k in zip(P,o)])))
surf("CULLET",parts("shape-tools/cullet-surface")); surf("POINT",[parts("point-page/point-surface")[1]])
for n,f,k in (("DUAL","turnable/dual-parts",range(18)),("BREADTH, balls and discs","turnable/breadth-parts",range(6)),("FEND","dual-faces/fend-complete",[0,1]),("STEM, ball","stem-page/stem-parts",[0,1,2,3,4]),("STEM, lump","stem-page/stem-parts",[5]),("STEM, average","3d-page/stem-turned-back",[3]),("LOCUS, piece 0","locus-page/locus-piece",[0]),("LOCUS, piece 1","locus-page/locus-piece",[1])):
    q=parts(f); S+=solid_points(n,np.concatenate([q[i][1] for i in k if i<len(q)]))
q=rd("one-offs/diagonal"); S+=solid_points("DIAGONAL, points",q); q=q[:len(q)//3*3]; S+=solids("DIAGONAL, triangles",q,np.arange(len(q)).reshape(-1,3))
for n in["dual","locus","stem","cullet","diagonal","point","breadth","slim"]:
    I=slim() if n=="slim" else solid_of(n)[0]; T=Target(I); r={}
    for m in S: a,b=T.match(m); r[m["name"]]=max(r.get(m["name"],0),a[0],b[0])
    print(f"{n}: {[(k,round(v,3)) for k,v in sorted(r.items(),key=lambda x:-x[1])[:4]]}",flush=True)
