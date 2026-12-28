"""Reads the search.  SPEED=WORK/own python -B speed_judge.py WORK     (all_rank.py of analysis/speed-matches gives the z)"""
import sys,os; W=sys.argv[1]; F=W+"/mid.npz"; sys.path.insert(0,"analysis/speed-matches"); sys.argv=["x",F,"/dev/null"]
from all_rank import *
A0=B[:,:,0]; A1,Z1=z_of(1); A2,Z2=z_of(2); SI=[s[0] for s in S]; TI=[t[0] for t in T]; ORG={"resDELOCK":"638dfa2d","cutDELOCK":"638dfa2d","resRETIO":"ce4089ca","cutRETIO":"ce4089ca","resLOCK":"d747a3b6","cutLOCK":"d747a3b6"}
own=lambda a,b:a==b or {a,b}<={"RESTORED","RAW"} or ORG.get(a)==b or ORG.get(b)==a or a[3:]==b[3:]
bk=[(Z[i,1,j],SI[i],TI[j]) for Z in (Z1,Z2) for i in range(len(SI)) for j in range(len(TI)) if not own(SI[i],TI[j])]; lim=max(bk)[0]; print("sides slow",len(SI),"sides fast",len(TI),"; best backwards z of two different sounds %.1f"%lim,max(bk)[1:])
print("controls, slowed 1.5 times:")
for i,k in enumerate(SI):
    if k in ORG:
        j=max((q for q in range(len(TI)) if TI[q]==ORG[k]),key=lambda q:Z2[i,0,q]); x=A2[i,0,j]; print("  %-10s z %.1f speed %.3f pieces in line %d best piece %.2f %s"%(k,Z2[i,0,j],x[1],x[4],x[7],"FOUND" if Z2[i,0,j]>lim and abs(x[1]/1.5-1)<.02 else "missed"))
print("RELOCK, restored and as posted: strongest forwards lines with other sounds, z")
for nm,sel in (("restored slower","RESTORED"),("as posted slower","RAW")):
    o=sorted([(Z[i,0,j],TI[j],T[j][1],SI[i],S[i][1],float(A[i,0,j,1]),float(A[i,0,j,7])) for A,Z in ((A1,Z1),(A2,Z2)) for i in range(len(SI)) if SI[i]==sel for j in range(len(TI)) if not own(SI[i],TI[j]) and not TI[j].startswith(("res","cut"))],reverse=True)[:4]; print(" ",nm,[("%.1f"%a[0],NM[a[1]][:22],"x%.2f"%a[5],"%.2f"%a[6]) for a in o])
for k,nm in (("638dfa2d","DELOCK"),("ce4089ca","RETIO"),("cd92ddab","REDLOC"),("d747a3b6","LOCK")):
    a=max(Z[i,0,j] for Z in (Z1,Z2) for i in range(len(SI)) if SI[i]=="RESTORED" for j in range(len(TI)) if TI[j]==k); b=max([Z[i,0,j] for Z in (Z1,Z2) for i in range(len(SI)) if SI[i]==k for j in range(len(TI)) if TI[j]=="RESTORED"],default=-9); s0=max(A0[i,0,j,0] for i in range(len(SI)) if SI[i]=="RESTORED" for j in range(len(TI)) if TI[j]==k); b0=np.percentile(A0[[i for i in range(len(SI)) if SI[i]=="RESTORED"],1][:,:,0],99); print("  %s: RELOCK slower z %.1f, RELOCK faster z %.1f, at the same speed strength %.2f (99 in 100 backwards lines: under %.2f)"%(nm,a,b,s0,b0))
