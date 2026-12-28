"""L3, second round: luck from the halves themselves; upper and lower part apart.  PYTHONPATH=analysis/woven-and-bar python -uB loyal_search2.py WORK > loyal_search2.txt"""
import loyal_search as S
from loyal_search import *
def half_views(h,k):
    "the upper (k=0) or lower (k=1) half of the quarter alone"
    o=[]
    for (sh,tr,fy,fx),v in views(h):
        x=v.swapaxes(0,1) if tr else v; n=len(x)//2; up=(k==0)==(fy==1); x=x[:n] if up else x[n:]; y=x.swapaxes(0,1) if tr else x; y=y-y.mean((0,1)); o.append(((sh,tr,fy,fx,0 if up else n),y/np.sqrt((y**2).sum())))
    return o
if __name__=="__main__":
    R={k:v for k,v in P.items() if k not in out_}
    st=S.rng.bit_generator.state; [mixed(RA) for _ in range(4)]; print("the strangers of the first round were:",[c[3] for c in cases(out_,2)],flush=True)
    N=[];V=[]
    for n,h in (("even",PA),("odd",PB)):
        N.append((n,"whole")); V.append(views(h))
        for k in (0,1): N.append((n,("upper","lower")[k]+" 64 rows of the quarter")); V.append(half_views(h,k))
        for _ in range(10): N.append((n,"luck")); V.append(views(mixed(h)))
    res=both(V,R)
    for n in ("even","odd"):
        for (a,b),r_ in zip(N,res):
            if a==n and b!="luck": print("  ",a,b,"%.3f"%r_[0],r_[1:])
        l=[r_[0] for (a,b),r_ in zip(N,res) if a==n and b=="luck"]; print("  ",n,"luck",np.round(np.sort(l),3).tolist(),flush=True)
    lim=max(r_[0] for (a,b),r_ in zip(N,res) if b=="luck"); ok=0; sc=[]
    for w,a,b,k in cases([q for q in big if q not in out_],20):
        for h,y,src in zip(plain(w),(a,b),k.split(" + ")):
            f=search([views(h)],{src:P[src]})[0]; q=search([views(y)],{src:P[src]})[0]; ok+=f[0]>lim and .8<f[2]/q[2]<1.25 and f[3][1:]==q[3][1:] and max(abs(i-j) for i,j in zip(f[4],q[4]))<=3; sc.append(f[0])
    print("planted: %d of 40 halves above %.3f and at the right place; scores 10%%, middle, 90%% %s"%(ok,lim,np.round(np.quantile(sc,[.1,.5,.9]),3).tolist()))
