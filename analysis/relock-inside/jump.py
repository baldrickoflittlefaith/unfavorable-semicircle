"""The step of the wave across each silence, without any model.  python -B jump.py WORK RELOCK.webm      Rules: CHECKS.txt"""
import sys
from across import *
def st(k): return np.ceil(E0+k*P).astype(int)      # first value of sounding stretch k
def en(k): return np.floor(S0+(k+1)*P-1e-6).astype(int)   # last value of sounding stretch k
med=lambda v:float(np.median(np.abs(v)))
def fore(x,k):
    """steps inside the stretches k: after 13 and after 133 samples, and between the ends of k and starts 5 s later"""
    i=(st(k)[:,None]+np.arange(20,440,60)); a=med(x[i+13]-x[i]); b=med(x[i+133]-x[i]); q=k[k+305<k.max()]; c=med(x[st(q+305)+6]-x[en(q)-6]); return a,b,c
def say(nm,x,p,q,k):
    """p: last stretches before a silence, q: first after it, k: stretches for the foretellings"""
    a,b,c=fore(x,k); m=med(x[st(q)+6]-x[en(p)-6]); near=[abs(np.log(m/v)) for v in (a,b,c)]; dec=max(a,b)/min(a,b)>=1.2; print("%-34s n %6d  measured %.4f  inserted %.4f  replaced %.4f  no link %.4f  %s"%(nm,len(p),m,a,b,c,"-> "+("inserted" if near[0]<near[1] else "replaced") if dec else "not decided"),flush=True); return m,a,b,c
def runs(dead):
    e=np.flatnonzero(np.diff(np.r_[0,dead.astype(int),0])); return e[::2],e[1::2]
if __name__=="__main__":
    W,f=sys.argv[1:3]; R=load(f); dead=states(R)
    for nm in ("LOCK","DELOCK","RETIO","HOLDOUT","HARVEST"):
        for m in ("inserted","replaced"):
            y=load(W+"/%s-%s.ogg"%(nm,m))[:,0]; d=dead[K0:K0+149*61]; k=np.flatnonzero(~d); k=k[(k>1)]; q=k[~d[k-1]]; say(nm+" "+m,y,q-1,q,k)
            s,z=runs(d); g=(s>1)&(z<len(d)-1); say("   its silent periods, "+m,y,s[g]-1,z[g],k)
    s,z=runs(dead); good=(s>2)&(z<len(dead)-3); s,z=s[good],z[good]; L=z-s
    pair=np.zeros(len(s),bool); j=np.flatnonzero((s[1:]-z[:-1])==1); pair[j]=pair[j+1]=True
    for c in (0,1):
        x=R[:,c]
        for a in range(0,1650,150): k=np.arange(max(2,a*61),min((a+150)*61,len(dead)-2)); k=k[~dead[k]]; q=k[~dead[k-1]]; say("side %d from %d s"%(c,a),x,q-1,q,k)
        k=np.flatnonzero(~dead)[2:-2]; say("side %d all"%c,x,(q:=k[~dead[k-1]])-1,q,k)
        one_=(L==1)&~pair; say("  single silent periods",x,s[one_]-1,z[one_],k)
        say("  breaks, first run",x,s[j]-1,z[j],k); say("  breaks, second run",x,s[j+1]-1,z[j+1],k); say("  breaks, across both and burst",x,s[j]-1,z[j+1],k)
