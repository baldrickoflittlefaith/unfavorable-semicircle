"""Test 3: SLIM against every solid of the collection.   usage: search.py COLLECTION.pkl"""
import sys,pickle,time; sys.path.insert(0,"analysis/slim-model"); from lib import *
S=pickle.load(open(sys.argv[1],"rb")); T=Target(slim()); R=[]; t=time.time()
for m in S:
    a,b=T.match(m); R.append((a[0],b[0],m["name"],m["fill"],a,b))
names={}
for r in R: x=names.setdefault(r[2],[0,0,None,None,None]); x[0]=max(x[0],r[0]); y=r[1]>x[1]; x[1]=max(x[1],r[1]); x[2:]=[r[3],r[5],r] if y else x[2:]
open("analysis/slim-model/scores.tsv","w").writelines(["overlap_right_angles\toverlap_free\tfill_of_the_best\tmodel\n"]+["%.4f\t%.4f\t%s\t%s\n"%(v[0],v[1],v[2],k) for k,v in sorted(names.items(),key=lambda q:-q[1][1])])
print(len(names),"models,",len(S),"solids,",round(time.time()-t),"s")
for j,l in ((0,"right-angle positions"),(1,"free turns")):
    v=np.array([x[j] for x in names.values()]); print("\n"+l+": median %.3f, 95%% %.3f, 99%% %.3f, 99.9%% %.3f, best %.3f; spread (sd) %.3f"%(*np.quantile(v,[.5,.95,.99,.999,1]),v.std()))
    for k,x in sorted(names.items(),key=lambda q:-q[1][j])[:15]: print("   %.3f  %s"%(x[j],k[:110]))
    print("   number of models by overlap, steps of 0.05 from 0:",np.histogram(v,np.arange(0,1.01,.05))[0].tolist())
g={}
for k,x in names.items(): g.setdefault(k.split("/")[0],[]).append(x[1])
print("\nbest by collection, free turns:"); [print("   %-24s %5d models  best %.3f  median %.3f"%(k,len(v),max(v),np.median(v))) for k,v in g.items()]
print("\nshapes of this project and Blender's:"); [print("   %.3f %.3f %s"%(x[0],x[1],k)) for k,x in sorted(names.items(),key=lambda q:-q[1][1]) if k.split("/")[0] in ("project","blender")]
best=sorted(names.items(),key=lambda q:-q[1][1])[:10]; by={(m["name"],m["fill"]):m for m in S}; print("\nare the ten best copies of each other? overlap of each with the best one:")
def points(m,n=26): G=grid(m); s=m["n"]/n*0+ (2711/m["vol"])**(1/3)*m["n"]; g=np.stack(np.meshgrid(*[np.arange(-40,41)]*3,indexing="ij"),-1).reshape(-1,3); i=np.floor(g/s*m["n"]+(m["N"]-1)/2+.5).astype(int); ok=((i>=0)&(i<m["N"])).all(1); g,i=g[ok],i[ok]; return g[G[tuple(i.T)]>0]
Q=Target(points(by[best[0][0],best[0][1][2]])); [print("   %.3f %s"%(Q.match(by[k,x[2]])[1][0],k[:110])) for k,x in best]
pickle.dump([(k,x) for k,x in best],open(sys.argv[1]+".best","wb"))
