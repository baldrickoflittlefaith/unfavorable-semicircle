"Step 5: the random brightness.   python -B analysis/fond-rows/bright.py PICS.npz WORKDIR"
import sys; from base import *; from scipy.stats import rankdata
F,m,n,h,B=load(sys.argv[1]); H,W=m.shape; L=30; R=np.random.default_rng(5); own=~B&(m>40)
t=np.array([np.median(n[L:,x][own[L:,x]],0) if own[L:,x].sum()>9 else np.full(3,-9) for x in range(W)])
ok=np.zeros((H,W),bool); ok[L:]=np.where(A,B[L:],np.abs(n-t).max(2)[L:]<=.15); f=np.where(F<=2,0,F)
Y={"largest":m,"average":f.mean(2),"luma":f@[.299,.587,.114],"length":np.sqrt((f**2).sum(2))}
G={"bands":A}; 
for k,c in (("olive",(.77,1,0)),("cyan",(0,1,1)),("red",(1,0,0)),("green",(0,1,0)),("blue",(0,0,1))): G[k]=~A&(np.abs(t-c).max(1)<=.12)
print("5a limits (1st, 99th of 100) and gap to an even spread")
for g,c in G.items():
    s=ok&c; o=[]
    for k,v in Y.items():
        a=np.sort(v[s]); lo,hi=np.percentile(a,[.5,99.5]); u=np.clip((a-lo)/(hi-lo),0,1); gap=np.abs(u-np.linspace(0,1,len(u))).max(); o.append("%s %3.0f-%3.0f gap %.3f"%(k,*np.percentile(a,[1,99]),gap))
    print("  %-6s %3d columns %5d pixels: "%(g,c.sum(),s.sum())+" | ".join(o))
print("   largest channel, counts in 16 steps of 16:"); 
for g,c in G.items(): print("  %-6s"%g,np.histogram(m[ok&c],16,(0,256))[0].tolist())
def ev(v,g): mu=np.bincount(g,v)/np.maximum(np.bincount(g),1); return ((mu[g]-v.mean())**2).mean()/v.var()
print("5b share of variance explained")
for nm,c in (("bands",A),("lines",~A)):
    s=ok&c; y,x=np.where(s); v=m[s]
    for k,g in (("row (its hue)",y),("column",x)): q=ev(v,g); S=[ev(R.permutation(v),g) for _ in range(500)]; print("  %s by %s: %.3f, luck %.3f (highest %.3f)"%(nm,k,q,np.mean(S),max(S)))
print("5c likeness of neighbours, column and row means taken off; luck = widest of 100 shuffles inside columns (100, not 500)")
def res(v,s):
    v=np.where(s,v,np.nan).copy(); 
    for _ in range(5): v-=np.nanmean(v,0,keepdims=True); v[L:]-=np.nanmean(v[L:],1,keepdims=True)
    return v
def co(a,b): k=~np.isnan(a)&~np.isnan(b); return np.corrcoef(rankdata(a[k]),rankdata(b[k]))[0,1]
import warnings; warnings.simplefilter("ignore")
for nm,c in (("bands",A),("lines",~A),("all together",A|True)):
    v=res(np.where(c,m,np.nan),ok&c)[L:]; v=v[:,c]; P=[("right %d"%d,(0,d)) for d in (1,2,3,4)]+[("below %d"%d,(d,0)) for d in (1,2,3,4)]
    r=lambda v:np.array([co(v[:v.shape[0]-a,:v.shape[1]-b],v[a:,b:]) for _,(a,b) in P]+[co(v[:-1,-1],v[1:,0])])
    q=r(v); S=np.array([r(np.apply_along_axis(R.permutation,0,v)) for _ in range(100)]); print("  %-12s "%nm+", ".join("%s %+.3f"%(k,z) for (k,_),z in zip(P+[("next across the row end",0)],q))+" | luck: neighbours within %.3f, row end within %.3f"%(np.abs(S[:,:-1]).max(),np.abs(S[:,-1]).max()))
st=B&~A; st[:L]=False; p=[(m[y][A&ok[y]]<m[y,x]).mean() for y,x in zip(*np.where(st))]; q=[(m[L:,x][ok[L:,x]]<m[y,x]).mean() for y,x in zip(*np.where(st))]
print("5d strays: %d; mean rank among the bands' pixels of their row %.3f, among their own column's pixels %.3f (0.5 = the same)"%(st.sum(),np.mean(p),np.mean(q)))
