"""The starts of CAB and MUL.  Use: python3 -B seq19.py SEED3PROGRAM ABFILES..."""
import sys,subprocess; sys.path.insert(0,"analysis/mnat-round3"); from seqs import *; from net import *
O="HRPGDIFBSNEKCJMAOQL"; let=dict(zip("ABCDEFGHIJKLMNOPQRS","eeeeqcusnnuscesq_es")); S=seqs(); Q=19
for nm in ("CAB","MUL"):
    v=np.array([O.index("ABCDEFGHIJKLMNOPQRS"[x-10]) if x>=0 else -1 for x in S[nm]]); f=0
    while (v[f:f+2]<0).any(): f+=1
    for h in range(19):
        w=np.where(v[f:f+45]>=0,(v[f:f+45]+h)%19,-1)
        for ab in sys.argv[2:]:
            r=subprocess.run([sys.argv[1],"0","700","1","1","30"],input=f"{Q} {len(w)}\n{' '.join(map(str,w))}\n"+open(ab).read(),capture_output=True,text=True).stdout.strip().split("\n")
            if len(r)>1:
                s,st=int(r[0].split()[1]),int(r[0].split()[3]); x=(run(st,s-f+len(v)).astype(np.int64)*Q//M)[s-f:]; k=v>=0; print(nm,"turn",h,"| first held clip",f,"is place",s,"| start",st,"|",int((x==(v+h)%19)[k].sum()),"of",int(k.sum()),"| order from 0:","".join(let[O[(i-h)%19]] for i in range(19)),"".join(O[(i-h)%19] for i in range(19)),"| lost clips:",[(int(j),let[O[(x[j]-h)%19]]) for j in np.flatnonzero(~k)[:20]],flush=True); break
