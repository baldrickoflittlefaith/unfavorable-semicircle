"""Test 2: PLANTED BY US. Models remeshed at another scale and shift are searched for among the collection.   usage: calib.py COLLECTION.pkl"""
import sys,pickle,time; sys.path.insert(0,"analysis/slim-model"); from lib import *
S=pickle.load(open(sys.argv[1],"rb")); K=pickle.load(open(sys.argv[1]+".keep","rb")); rng=np.random.default_rng(1); by={}; [by.setdefault(m["name"],[]).append(m) for m in S]; names=list(by); done=0; res=[]; wrong=[]
print("PLANTED BY US. right = overlap of the model with its own remeshed form; wrong = best of 250 other models drawn at random"); print(len(K),"models kept with their triangles")
for i in rng.permutation(len(K)):
    n,V,F=K[i]; free=done%2==1 and done>=0 and sum(r[1] for r in res)<12; A=Rotation.random(random_state=int(i)).as_matrix() if free else AXIS[rng.integers(48)]; sc=rng.uniform(.78,.95); X=remesh_like(V,F,sc,rng,A)
    if len(X)<500: continue
    T=Target(X); j=1 if free else 0; r=max(T.match(m)[j][0] for m in by[n]); o=[names[k] for k in rng.permutation(len(names))[:250] if names[k]!=n]; w=sorted(((max(T.match(m,free)[j][0] for m in by[k]),k) for k in o),reverse=True)
    P=V[F]; a=np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1); q=P[rng.choice(len(P),9000,p=a/a.sum())]; u,v=np.sort(rng.random((2,9000)),0); pt=solid_points("x",q[:,0]*u[:,None]+q[:,1]*(v-u)[:,None]+q[:,2]*(1-v)[:,None]); rp=T.match(pt[0],free)[j][0] if pt else 0
    res.append((n,free,r,w[0][0],rp)); print("%-5s scale %.2f points %5d right %.3f wrong %.3f, second wrong %.3f | right model known only as surface points %.3f | %s <> %s"%("free" if free else "right",sc,len(X),r,w[0][0],w[1][0],rp,n[:60],w[0][1][:50]),flush=True); done+=1
    if done==36: break
for f,l in ((False,"right angles"),(True,"free")):
    x=[r for r in res if r[1]==f]; print(l,": right model first in",sum(r[2]>r[3] for r in x),"of",len(x),"| over 0.70 in",sum(r[2]>.7 for r in x),"| lead over 0.10 in",sum(r[2]-r[3]>.1 for r in x),"| least right %.3f, median right %.3f, median best wrong %.3f, highest wrong %.3f"%(min(r[2] for r in x),np.median([r[2] for r in x]),np.median([r[3] for r in x]),max(r[3] for r in x)),"| known as points only: first in",sum(r[4]>r[3] for r in x),"median %.3f"%np.median([r[4] for r in x]))
