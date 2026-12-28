import numpy as np,sys
BP,BS=sys.argv[1]+"/bp",sys.argv[1]+"/bs"; exec(open(BS+"/s.py").read().split("f=split(")[0].replace('BP,BS=sys.argv[1]+"/bp",sys.argv[1]+"/bs"; ','')) if 0 else None
z=np.load(BS+"/old_cube.npz"); e=z["2.74e"]; p2=np.load(BS+"/path2.npz"); s=p2["2.74s"]; B0=18464; C0=B0+98816; D0=C0+768*15; E0=D0+16*386*15
D=s[(s>=D0)&(s<E0)]-D0; Y=s[(s>=B0)&(s<C0)]-B0; E=s[s>=E0]-E0; O=s[(s>=C0)&(s<D0)]-C0; t=np.bincount(D//15%386,minlength=386)+np.bincount(Y%386,minlength=386); tn=np.bincount(E//225,minlength=768)+np.bincount(O//15,minlength=768)
ok=t>=20; ind=np.array([ok[a]&ok[b] for a,b in e]); print("induced not found",[(e[i].tolist(),tn[i]) for i in np.flatnonzero(ind&(tn<8))],"found not induced",[(e[i].tolist(),tn[i]) for i in np.flatnonzero(~ind&(tn>=8))]); print("counts",tn[ind].tolist())
deg=np.bincount(e[ind].ravel(),minlength=386); far=[15,36,80,93,116,141,148,150,155,158,180,199,200,304,309,374,381]; print("degree of far",deg[far]); iso=np.flatnonzero(ok&(deg==0)); print("isolated",iso.tolist())
nb={i:set() for i in range(386)}
for a,b in e[ind]: nb[a].add(b); nb[b].add(a)
F=set()
for a in nb:
    for b in nb[a]:
        for c in nb[a]:
            if b<c:
                for d in nb[b]&nb[c]-{a}: F.add(tuple(sorted((a,b,c,d))))
print("faces",len(F),"face corners",len({x for f in F for x in f})); np.savez(BS+"/start.npz",ok=ok,tn=tn)
