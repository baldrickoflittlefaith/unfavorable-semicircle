"""1b' again without groups in a line, and with a control of loose points.  nice PYTHON -B repair.py WORK"""
import sys, os, numpy as np; from place import groups, BOX; from ourvideo import send; from decode import rgb; import edges
W=sys.argv[1]; D=groups(W,"dual"); r=np.random.default_rng(3); f=W+"/dual-loose.npy"
if not os.path.exists(f):
    i=np.concatenate([np.arange(t,t+1000) for t in np.linspace(0,len(D)-1000,20).astype(int)]); m=D[i].mean(1); X=m[:,None]+r.normal(0,.43,(len(m),3,3)); q,kb=send(W+"/loose.webm",np.repeat(X.reshape(-1,3),2,0),13.4); P=rgb(q).reshape(-1,2,3).mean(1).reshape(-1,3,3); np.save(f,P); print("loose points, %.0f kbit/s, true mean squared side %.2f"%(kb,((X-np.roll(X,1,1))**2).sum(2).mean()))
def height(T): A=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1); return A/np.linalg.norm(T-np.roll(T,1,1),axis=2).max(1)
def thin(T,h=.8): T=T.copy(); T[height(T)<=h]=T[height(T)<=h].mean(1,keepdims=True); return T            # lines are made into points, which run() leaves out
S=dict(DUAL=D,FEND=groups(W,"fend"),loose=np.load(f),ctl7=np.load(W+"/dual-ctl7.npy"),ctl8=np.load(W+"/dual-ctl8.npy"),true8=np.load(W+"/dual-true8.npy"))
for n,T in S.items():
    big=np.linalg.norm(T-np.roll(T,1,1),axis=2).min(1)>1.2; print("\n%s: mean squared sides"%n,((T-np.roll(T,-1,1))**2).sum(2).mean(0).round(2),"; of groups with sides over 1.2, in a line (height under 0.8): %.2f"%(height(T[big])<.8).mean())
    for nm,X in (("first method",T),("no lines",thin(T))): o=[edges.run(n,X,L,True) for L in (1,64)]; print("   %-13s next group: opposite %d, same %d (%.2f); 64 groups: %d, %d (%.2f)"%(nm,*o[0],o[0][0]/max(sum(o[0]),1),*o[1],o[1][0]/max(sum(o[1]),1)))
