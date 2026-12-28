"""Applies the marks of step 1 to r/*.npz.  LOOPS=workfolder python -B table.py > returns.txt   Row: soundtrack, seconds, channel+range, marks (needed likeness), share of pieces that return, SHARP share, delays with most pieces: delay xN (* = STRONG only, the mark can't be met) (middle likeness; middle second/first; from-to of the first playing)"""
import os,sys,glob,numpy as np; W=os.environ["LOOPS"]+"/"; N={}; 
for f in ("list.tsv","ctl.tsv"):
    for l in open(W+f): r=l.rstrip("\n").split("\t"); N[r[0]]=(float(r[1]),r[4].split("/")[-1][:34])
no=[]; 
for k,(dur,nm) in N.items():
    if not os.path.exists(W+"r/%s.npz"%k): print("NOT DONE",k,nm); continue
    z=np.load(W+"r/%s.npz"%k); got=False
    for q in z.files:
        R=z[q]
        if not len(R): continue
        b=R[R[:,4]==1]; a=R[R[:,4]==0]; bk=np.abs(b[:,2]).max() if len(b) else 0; mark=max(.15,1.5*bk); weak=mark>.9; mark=max(.9,bk+.1) if weak else mark; P=41. if q[-1]=="C" else 8.192; hop=P/2 if dur<600 else P; tol=.010 if q[-1]=="C" else .002; g=a[np.abs(a[:,2])>=mark]; g=g[np.lexsort((g[:,0],g[:,1]))]
        if not len(g): continue
        # neighbours: same delay, next piece
        keep=np.zeros(len(g),bool)
        for i in range(len(g)):
            j=np.searchsorted(g[:,1],g[i,1]-tol); 
            while j<len(g) and g[j,1]<=g[i,1]+tol:
                if j!=i and abs(abs(g[j,0]-g[i,0])-hop)<hop*.1: keep[i]=True; break
                j+=1
        if dur<40: keep|=True
        h=g[keep]
        if not len(h): continue
        got=True; out=[]; used=np.zeros(len(h),bool); D={}
        for i in range(len(h)): D.setdefault(round(h[i,1]/(2*tol)),[]).append(i)
        top=sorted(D.values(),key=lambda v:-len(v))[:5]
        for v in top: v=h[v]; out.append("%.4f x%d (%.2f; %.2f; %.0f-%.0f)"%(np.median(v[:,1]),len(v),np.median(np.abs(v[:,2])),np.median(v[:,3]),v[:,0].min(),v[:,0].max()+P))
        n=len(np.unique(a[:,0])); print("%s\t%.0f\t%s\t%s\t%.2f\t%.0f%% of %d\tsharp %.0f%%\t%d delays\t%s"%(k,dur,nm,q+("*" if weak else ""),mark,100*len(np.unique(h[:,0]))/n,n,100*np.mean(h[:,3]<=.5),len(D)," | ".join(out)))
    if not got: no.append("%s %s"%(k,nm))
print("\nNO RETURN (%d): "%len(no)+"; ".join(no))
