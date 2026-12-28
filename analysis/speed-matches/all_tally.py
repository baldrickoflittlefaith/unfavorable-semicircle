"""Our controls and the size of the search.  SPEED=work python -B all_tally.py RUNFOLDER"""
import sys; R=sys.argv[1]+"/"; W=None
import os,numpy as np; W=os.environ["SPEED"]+"/"; C=[l.rstrip("\n").split("\t") for l in open(W+"ctl.tsv")]; TW={"638dfa2d":["VnKjj"],"0c134c4e":["U4Gto"],"e92ae4d9":["BROTHER 16-iW"],"6c22b8d3":["COEF.mp4"]}
NM={l.split("\t")[0]:l.rstrip("\n").split("\t")[4] for l in open(W+"list.tsv")}; found={}
sys.argv=["x",R+"mid.npz","/dev/null"]; import all_rank as K
for cfg in ("short","mid","low"):
    z=np.load(R+cfg+".npz"); K.B,K.S,K.T=z["best"],z["slow"],z["targets"]; A,Z=K.z_of(2); S,T=K.S,K.T; ct=np.array([s[0].startswith("ctl") for s in S]); cT=np.array([t[0].startswith("ctl") for t in T]); D=Z.copy(); D[ct]=-9; D[:,:,cT]=-9; sm=S[:,0][:,None]==T[:,0][None]; bk=np.where(sm,-9,D[:,1]); ud=np.where(sm,-9,D[:,2])
    i=np.unravel_index(np.argsort(-bk,axis=None)[:400],bk.shape); un=[(bk[a,b],NM[S[a][0]].split("/")[-1][:22],NM[T[b][0]].split("/")[-1][:22]) for a,b in zip(*i) if not (S[a][0] and any(all(w in NM[k] for k in (S[a][0],T[b][0])) for w in ("CLEAN","MOTH","moth"))) and "moth" not in NM[T[b][0]]]
    lim=un[0][0]; ps=len(set(S[:,0]))*len(set(T[:,0])); print("%s: %d sides slow x %d sides fast, %d pairs of soundtracks, pieces %d. Best backwards line of two different sounds: z %.1f (%s, %s)"%(cfg,len(S),len(T),ps,S[:,3].astype(int).sum(),*un[0]))
    for k,src,q,a,nm,h in C:
        q=float(q); ok=0; 
        for x in np.flatnonzero(S[:,0]==k):
            for y in range(len(T)):
                if T[y][0]==src or any(w in NM[T[y][0]] for w in TW.get(src,[])):
                    r=A[x,0,y]
                    if abs(r[1]/q-1)<.025: ok=max(ok,Z[x,0,y])
        found.setdefault(k,[]).append((ok>lim)*1); print("   %s x%g %s under %s: z %.1f %s"%(NM[src].split("/")[-1][:14],q,nm,NM[h].split("/")[-1][:12],ok,"FOUND" if ok>lim else "over 0 but not over the luck" if ok>0 else "missed"))
for n in ("alone","half","quarter"): v=[max(found[c[0]]) for c in C if c[4]==n]; print(n,"found by at least one pass: %d of %d"%(sum(v),len(v)),[c[2] for c in C if c[4]==n and not max(found[c[0]])])
