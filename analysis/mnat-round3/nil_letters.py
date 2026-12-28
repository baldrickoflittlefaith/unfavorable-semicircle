"""NIL's letters against .NET's Random(205360484).Next(36): all letters held, controls, the blanks filled, and the moment of the start on the clock of 10 April."""
import sys,csv,datetime as dt,numpy as np; sys.path.insert(0,"analysis/mnat-round3"); from net import *
S=int(sys.argv[1]) if len(sys.argv)>1 else 205360484
N="".join(open("transcripts/nil.txt",encoding="utf-8").read().split()); n=len(N); x=run(S,n+2000).astype(np.int64)
for nm,al in (("0-9 then A-Z","0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"),("A-Z then 0-9","ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")):
    P=np.array(list(al))[(x*36//M).astype(int)]; T=np.array(list(N)); k=T!="-"
    print(nm,": agree",int((P[:n]==T)[k].sum()),"of",int(k.sum()),"held; moved by one:",int((P[1:n+1]==T)[k].sum()),"; first 60",("".join(P[:60])),"held",N[:60])
    if (P[:n]==T)[k].mean()>.5:
        bad=np.flatnonzero(k&(P[:n]!=T)); print("   differing places:",[(int(i),T[i],P[i]) for i in bad][:60])
        q=np.array(list("".join(P))); O=[r for r in csv.DictReader(open("analysis/mnat-repo/first/april-10-cells.tsv"),delimiter="\t")]; print("   10 April:",sum(q[int(r["cell_in_NIL"])]==r["character"] for r in O),"of",len(O)); fill=[r for r in O if N[int(r["cell_in_NIL"])]=="-"]; print("   at NIL's blanks, 10 April has:",[(r["cell_in_NIL"],r["character"],str(q[int(r["cell_in_NIL"])])) for r in fill])
ms=(S-148804013)%M
for k in range(-2,3):
    base=1460246400000; e=base-(base-ms)%M+k*M; print("   if the computer ran without a restart:",dt.datetime.fromtimestamp(e/1000,dt.timezone.utc))
