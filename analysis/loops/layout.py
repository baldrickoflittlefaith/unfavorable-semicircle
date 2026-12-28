"""Where was each moment played first?  LOOPS=workfolder python -B layout.py ID:RANGE ... > layout.txt     Uses the kept pairs of step 1. A pair says: the piece at s comes again d later. For every moment, the earliest first playing that a chain of pairs leads to; neighbouring moments with one distance are joined. '-' = not heard before."""
import os,sys,numpy as np; W=os.environ["LOOPS"]+"/"; N={l.split("\t")[0]:l.rstrip("\n").split("\t") for l in open(W+"list.tsv")}; tt=lambda s:"-" if s<0 else "%d:%02d:%05.2f"%(s//3600,s%3600//60,s%60)
for a in sys.argv[1:]:
    k,q=a.split(":")[:2]; dmin=float(a.split(":")[2]) if a.count(":")>1 else 2; R=np.load(W+"r/%s.npz"%k)[q]; dur=float(N[k][1]); b=np.abs(R[R[:,4]==1][:,2]).max(); P=41. if q[-1]=="C" else 8.192; R=R[(R[:,4]==0)&(np.abs(R[:,2])>=max(.15,1.5*b))&(R[:,1]>=dmin)]; n=int(dur/P)+1; first=np.full(n,np.nan)
    for i in range(n):
        t=(i+.5)*P; h=R[(R[:,0]+R[:,1]<=t)&(R[:,0]+R[:,1]+P>t)]; c=[]
        for s,d in h[:,:2]:
            u=t-d; f=first[min(n-1,int(u/P))]; D=d+(f if f==f else 0)     # distance back to the first playing
            c.append(D)
        if c:
            c=np.array(c); v=np.round(c/.05); val,cnt=np.unique(v,return_counts=True); ok=val[cnt>=max(1,cnt.max()/3)]; first[i]=np.median(c[v==ok.max()])
    seg=[]
    for i in range(n):
        d=first[i]
        if seg and ((d!=d and seg[-1][2]!=seg[-1][2]) or abs(d-seg[-1][2])<.12): seg[-1][1]=i
        else: seg.append([i,i,d])
    print("\n%s %s %s %s: %.0f%% heard before"%(k,q,N[k][4].split("/")[-1][:30],tt(dur),100*np.mean(first==first)))
    for x,y,d in seg:
        if y-x>=2: print("  %s to %s  %s"%(tt(x*P),tt(min(dur,(y+1)*P)),"new" if d!=d else "= %s to %s, first played %.3f s earlier"%(tt(x*P-d),tt((y+1)*P-d),d)))
