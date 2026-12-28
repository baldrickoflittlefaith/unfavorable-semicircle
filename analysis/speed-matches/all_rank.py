"""Leads, each measured against its own luck.  SPEED=work python all_rank.py FILE.npz OUT.tsv [how many]    60 of class 2 (1.10 and more) forwards, 40 backwards, 20 of class 1 without a stronger line at 1.00
z = (log strength - level of the slow side - level of the target side) / spread. Levels: medians of the lines backwards and upside down, by turns over rows and columns; spread: from the same two."""
import sys,os,warnings,numpy as np; warnings.simplefilter("ignore"); W=os.environ["SPEED"]+"/"; z=np.load(sys.argv[1]); B,S,T=z["best"],z["slow"],z["targets"]; n=int(sys.argv[3]) if len(sys.argv)>3 else 60
NM={l.split("\t")[0]:l.rstrip("\n").split("\t")[4].split("/")[-1][:30] for l in open(W+"list.tsv")}
def z_of(cl):
    A=B[:,:,cl]; L=np.log(np.maximum(A[...,0],.02)); L0=L[:,1:]; X=np.where(A[:,1:,:,0]>0,L0,np.nan); c=np.zeros(len(T))
    for _ in range(6): r=np.nan_to_num(np.nanmedian(X-c,axis=(1,2)),nan=-9); c=np.nan_to_num(np.nanmedian(X-r[:,None,None],axis=(0,1)))
    D=np.abs(X-r[:,None,None]-c); sr=np.nanpercentile(D,68,axis=(1,2)); sc=np.nanpercentile(D,68,axis=(0,1)); sd=np.sqrt(np.nan_to_num(sr,nan=1)[:,None]*np.nan_to_num(sc,nan=1))+.05
    Z=(L-r[:,None,None]-c)/sd[:,None]; Z[A[...,0]<=0]=-9; return A,Z
CT=lambda k:k.startswith("ctl")
def top(Z,d,m,ctl,skip=None):
    seen=set(); res=[]
    for i in np.argsort(-Z[:,d],axis=None)[:200000]:
        a,b=np.unravel_index(i,Z[:,d].shape); k=tuple(sorted((S[a][0],T[b][0])))
        if k in seen or (CT(k[0]) or CT(k[1]))!=ctl or (skip is not None and skip[a,b]): continue
        seen.add(k); res.append((a,b))
        if len(res)>=m: break
    return res
if __name__=="__main__":
    out=open(sys.argv[2],"w"); A2,Z2=z_of(2); A1,Z1=z_of(1); m01=B[:,0,:2,:,0].max(1); sk2=(m01>A2[:,0,:,0])&(A2[:,0,:,1]<1.16); LS=np.array([float(x[2])<15 for x in S]); LT=np.array([ (float(x[2])/(20 if "short" in sys.argv[1] else 4))<15 for x in T]); cl=LS[:,None]|LT[None]; sk2|=cl; skb=cl; sh=cl|(B[:,0,0,:,0]>=B[:,0,1,:,0])
    for nm,A,Z,d,m,ctl,sk in (("forwards, 1.10 and more",A2,Z2,0,n,False,sk2),("forwards, 1.02 to 1.09",A1,Z1,0,n//3,False,sh),("backwards",A2,Z2,1,n*2//3,False,skb),("upside down (not checked)",A2,Z2,2,10,False,None),("OUR CONTROLS",A2,Z2,0,45,True,None)):
        print("== "+nm)
        for a,b in top(Z,d,m,ctl,sk):
            x=A[a,d,b]; print("z %.1f  %.3f x%.3f n%d best %.2f | %s %s from %.0f -> %s %s %.1f"%(Z[a,d,b],x[0],x[1],x[4],x[7],NM[S[a][0]],S[a][1],x[2],NM[T[b][0]],T[b][1],x[3]))
            if d<2 and not ctl: out.write("\t".join([S[a][0],S[a][1],T[b][0],T[b][1],"%.4f"%x[1],"%.1f"%(x[2]),"%.1f"%(x[3]+(x[2]/x[1] if d==0 else -x[2]/x[1])),"fb"[d],"%.2f"%Z[a,d,b],"%d"%x[4]])+"\n")
