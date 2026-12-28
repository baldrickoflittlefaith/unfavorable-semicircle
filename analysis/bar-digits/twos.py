"""Is a shape of a fifth two signs that look nearly alike?   PY -B analysis/bar-digits/twos.py SOURCE > analysis/bar-digits/twos.txt"""
import sys; sys.path.insert(0,"analysis/bar-digits"); from measure import *
def one(x): return -.5*len(x)*(np.log(2*np.pi*x.var())+1)
def two(x):
    b=-1e18
    for q in(.25,.5):
        m=np.quantile(x,[q,1-q+.01]); s=np.full(2,x.var()*.6); w=np.array([.5,.5])
        for _ in range(300): p=w*np.exp(-(x[:,None]-m)**2/2/s)/np.sqrt(2*np.pi*s); t=p.sum(1); p/=t[:,None]; n=p.sum(0); w=n/len(x); m=(p*x[:,None]).sum(0)/n; s=((x[:,None]-m)**2*p).sum(0)/n+1e-3
        l=np.log(t).sum()
        if l>b: b,r=l,(m.round(1).tolist(),w.round(2).tolist())
    return b,r
def rest(d):
    c,lab=d["c"],d["lab"]; k=len(d["R"]); y=c[:,1:9].reshape(-1,4); own,pv,nx=lab[:,1:9].ravel(),lab[:,0:8].ravel(),lab[:,2:10].ravel(); pl=np.tile(np.arange(8),len(lab)); out=np.zeros_like(y)
    for u in range(k):
        m=own==u; X=np.c_[np.eye(k)[pv[m]],np.eye(k)[nx[m]][:,1:],np.eye(8)[pl[m]][:,1:]]; out[m]=y[m]-X@np.linalg.lstsq(X,y[m],rcond=None)[0]
    return out,own
def report(z):
    z=z[(np.abs(z-np.median(z,0))<40).all(1)]; e,v=np.linalg.eigh(np.cov(z.T)); x=z@v[:,-1]; b2,r=two(x); return e[::-1],2*(b2-one(x))-3*np.log(len(x)),r,v[:,-1]
if __name__=="__main__":
    y=np.load(sys.argv[1]+"/brother.y.npy",mmap_mode="r"); d=read(y); z,own=rest(d); rng=np.random.default_rng(0); print("spread of what is left (variances along the four main directions, levels squared) and gain in BIC of two peaks over one")
    for u in np.argsort(-d["share"]): e,b,r,v=report(z[own==u]); print("  levels",d["R"][u].round().astype(int).tolist(),f"share {d['share'][u]:.3f}: variances",e.round(1).tolist(),f"| two peaks: gain {b:.1f}, peaks {r[0]} weights {r[1]}, direction {v.round(2).tolist()}")
    print("made pairs: half of the cells of a shape of a tenth moved by g levels in a random direction; largest variance, gain in BIC (median, least of 20)")
    rare=np.argsort(d["share"])[:4]
    for g in(2,4,6,8,10,12,15,18):
        q=[]
        for t in range(20):
            x=z[own==rare[t%4]].copy(); u=rng.normal(size=4); x+=np.where(rng.random(len(x))<.5,.5,-.5)[:,None]*g*u/np.linalg.norm(u); e,b,_,_=report(x); q.append((e[0],b))
        q=np.array(q); print(f"  {g} levels apart: variance {np.median(q[:,0]):.0f}, least {q[:,0].min():.0f}; gain {np.median(q[:,1]):.0f}, least {q[:,1].min():.0f}; gain over 10 in {(q[:,1]>10).sum()} of 20")
