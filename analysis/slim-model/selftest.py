import sys,time; sys.path.insert(0,"analysis/slim-model"); from lib import *
def ball(c,r,n=24):
    u,v=np.meshgrid(np.linspace(0,np.pi,n),np.linspace(0,2*np.pi,2*n+1)[:-1],indexing="ij"); V=np.stack([np.sin(u)*np.cos(v),np.sin(u)*np.sin(v),np.cos(u)],-1).reshape(-1,3)*r+np.array(c); m=2*n; F=[]
    for i in range(n-1):
        for j in range(m): a,b,c_,d=i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j; F+=[(a,d,c_),(a,c_,b)]
    return V,np.array(F)
def join(*P): V=[];F=[];o=0; [(V.append(v),F.append(f+k)) for (v,f),k in zip(P,np.cumsum([0]+[len(p[0]) for p in P[:-1]]))]; return np.concatenate(V),np.concatenate(F)
A=join(ball((0,0,0),1),ball((1.2,.3,0),.6),ball((-.3,1.1,.6),.5)); s=solids("three balls",*A); print([(x["fill"],x["vol"]) for x in s],"volume of the unit ball alone",4/3*np.pi*(RES/ (2+.8))**3)
rng=np.random.default_rng(0); T=Target(slim()); T.match(s[0]); t=time.time(); r=T.match(s[0]); print("SLIM against three balls",[round(x[0],3) for x in r],round(time.time()-t,3),"s")
R=Rotation.random(random_state=3).as_matrix(); 
for tu in (None,R): t=time.time(); q=Target(remesh_like(*A,.83,rng,tu)); print(len(q.X),[[round(x[0],3) for x in q.match(y)] for y in s],round(time.time()-t,3),"s")
