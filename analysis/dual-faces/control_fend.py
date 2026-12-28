"""Y1: the list of chart 3's Remesh, sent as FEND was.  nice PYTHON -B control_fend.py WORK OLDWORK"""
import sys, itertools, numpy as np; from place import groups, rule; from ourvideo import send; from decode import rgb
W,O=sys.argv[1:3]; n=256; S=np.load(O+"/sheet-8-SMOOTH.npz"); B=np.load(O+"/sheet-8-BLOCKS.npz"); M=np.load(W+"/match.npz"); P=np.load(O+"/chart3.npy").reshape(-1,3); lo,hi=P.min(0),P.max(0); side=(hi-lo).max()/.9; org=(lo+hi)/2-side/2; box=side/n
b=(B["V"][B["F"]]-org)/box; c=b.mean(1); d=(b.max(1)-b.min(1)).argmin(1); e=np.floor(c+.01).astype(int); a=np.arange(len(e)); e[a,d]=np.floor(c[a,d]-.5+.01); lin=((d*n+e[:,0])*n+e[:,1])*n+e[:,2]; R=np.full(3*n**3,-1,np.int32); R[lin]=np.arange(len(lin)); R=R.reshape(3,n,n,n)
i=np.concatenate([np.arange(t,t+1000) for t in np.linspace(0,289721-1000,20).astype(int)]); Q=S["V"][S["F"]]; TR=list(itertools.permutations(range(4),3)); nm=lambda t:"".join(str(x+1) for x in t); F=groups(W,"fend"); j=np.concatenate([np.arange(t,t+1000) for t in np.linspace(0,len(F)-1000,20).astype(int)])
def judge(name,T):
    u=(T.mean(1)-org)/box; best=max((rule.chain(u+np.array(s),R,1.,1,1)[1],s) for s in itertools.product((-.25,0,.25),repeat=3)); o,_=rule.chain(u+np.array(best[1]),R,1.,1,1); ok=o>=0; f=R.ravel()[o[ok]]; x=T[ok]-T[ok].mean(1,keepdims=True); r=[]
    for t in TR: y=Q[f][:,list(t)]; y=y-y.mean(1,keepdims=True); r.append((float((x*y).sum()/np.sqrt((x**2).sum()*(y**2).sum())),nm(t)))
    print("%-34s placed %.3f of %d; corners"%(name,ok.mean(),len(T))," ".join("%s %.3f"%(b,a) for a,b in sorted(r,reverse=True)[:5]),"; mean squared sides",((T-np.roll(T,-1,1))**2).sum(2).mean(0).round(2),flush=True)
judge("FEND, 20 stretches",F[j])
for t in ((1,2,0),(1,3,0)): X=Q[i][:,list(t)]; judge("true "+nm(t),X); z,kb=send(W+"/f.webm",X.reshape(-1,3),14.8); T=rgb(z).reshape(-1,3,3); np.save(f"{W}/fend-ctl{nm(t)}.npy",T); judge("sent through a video %s"%nm(t),T)
