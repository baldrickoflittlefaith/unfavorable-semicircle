"""Shared by fill.py and control.py: fills the ticks where every copy reads 0 by the path with the fewest jumps."""
import numpy as np
def fill(Y,ca,cb):
    """Y copies x ticks of sums; returns A. state A=-1 or +1; B_c = Y_c - A must be -1 or 1"""
    n=Y.shape[1]; ok=np.stack([(np.abs(Y-a)==1).all(0) for a in (-1,1)]); A=np.zeros(n,"i1"); A[ok[0]&~ok[1]]=-1; A[ok[1]&~ok[0]]=1; bad=~ok[0]&~ok[1]; free=(ok[0]&ok[1]); u=np.nonzero(~free)[0]
    # runs of free ticks: the same sums (all 0) throughout, so the state can only change all together; decide each run by its two ends
    d=np.diff(np.r_[0,free.astype("i1"),0]); s=np.nonzero(d==1)[0]; e=np.nonzero(d==-1)[0]-1; Yb=Y
    def end(k):      # cost of joining state a in the run to the certain tick k
        k=np.clip(k,0,n-1); a0=A[k]; c=[]
        for a in (-1,1): c.append((a!=a0)*ca+sum(((-a)!=(Yb[q,k]-a0))*cb for q in range(len(Yb))))
        return np.where((a0==0)[None],0,np.array(c))
    L,R=end(s-1),end(e+1); allflip=ca+len(Y)*cb; T=L+R; best=T.argmin(0); one=T.min(0); lo=L.argmin(0); ro=R.argmin(0); two=L.min(0)+R.min(0)+allflip; split=(two<one)&(lo!=ro)
    for j in range(len(s)):
        if split[j]: m=(s[j]+e[j]+1)//2; A[s[j]:m]=2*lo[j]-1; A[m:e[j]+1]=2*ro[j]-1
        else: A[s[j]:e[j]+1]=2*best[j]-1
    return A,free,bad,len(s),int(split.sum()),int((np.abs(T[0]-T[1])<1e-9).sum())
def rate(A): return np.mean(A[1:]!=A[:-1])
