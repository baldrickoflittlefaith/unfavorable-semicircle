import numpy as np,sys
BP,BS=sys.argv[1]+"/bp",sys.argv[1]+"/bs"; sys.argv=["",BP,BS]; sys.path[:0]=["analysis/breadth-steps"]; import path as P
bc=np.bincount; z=np.load(BS+"/old_cube.npz"); nz=lambda v:v/np.linalg.norm(v,axis=1)[:,None]; v,e=nz(z["2.74v"]),z["2.74e"]; p2=np.load(BS+"/path2.npz")
B0=18464; C0=B0+98816; D0=C0+768*15; E0=D0+16*386*15
def split(s):
    D=s[(s>=D0)&(s<E0)]-D0; Y=s[(s>=B0)&(s<C0)]-B0; E=s[s>=E0]-E0; O=s[(s>=C0)&(s<D0)]-C0
    return bc(D//15%386,minlength=386),bc(Y%386,minlength=386),bc(E//225,minlength=768),bc(O//15,minlength=768),D,Y,E,O
c,y,n,o,D,Y,E,O=split(p2["2.74s"]); t=c+y; tn=n+o
print("P1 corner counts sorted",np.sort(t).tolist()); print("edge counts",np.sort(tn).tolist())
ok=t>=20; oe=tn>=8; print("corners",ok.sum(),"edges",oe.sum(),"induced",sum(ok[a]&ok[b] for a,b in e),"both",sum(ok[a]&ok[b]&oe[i] for i,(a,b) in enumerate(e)))
print("set",np.flatnonzero(ok).tolist())
f=split(p2["far2.74s"]); print("far corners",[(int(i),int(f[0][i]),int(f[1][i])) for i in np.flatnonzero(f[0]+f[1])])
# part 2 with small ball
r=P.r; far=(r>30).all(1); sm=(r<7).all(1); W=np.flatnonzero(far|sm); print("small-small",sm.sum(),"far",far.sum()); P.CUT,P.SIG=4.5,1.2
for nm,sg in(("mirrored",-1),("as it is",1)):
    V=sg*v; Q=P.places(v=V); 
    # small ones: tolerance by own scale
    P.CUT,P.SIG=2.5,.8; a=P.cands(Q,P.slots(e),np.flatnonzero(sm)); P.CUT,P.SIG=4.5,1.2; b=P.cands(P.places(v=-v),P.slots(e),np.flatnonzero(far)); w=np.concatenate([a[2]/(2*.8**2),b[2]/(2*1.2**2)])*2*1.2**2; I=np.concatenate([a[0],b[0]]); s=np.concatenate([a[1],b[1]]); u=np.lexsort((s,I)); I,s,w=I[u],s[u],w[u]; p=P.path(I,s,w); on=I[p]; sc=(8-w[p]/(2*1.2**2)).sum(); S=np.isin(on,np.flatnonzero(sm)); g=split(s[p][S]); print(nm,"on path small",S.sum(),"of",sm.sum(),"far",(~S).sum(),"score",round(sc),"small corners",[(int(i),int(g[0][i]+g[1][i])) for i in np.flatnonzero(g[0]+g[1]>=8)],"edges",[(e[i].tolist(),int(g[2][i]+g[3][i])) for i in np.flatnonzero(g[2]+g[3]>=5)])
