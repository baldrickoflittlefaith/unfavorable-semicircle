import sys; sys.path.insert(0,"analysis/point-order")
from faces import *
def wall(u,D,near):
    n=len(u); i=np.arange(n); r=np.round(u); on0=np.abs(u-r)<near; three=on0.all(1); on0[i[three],np.abs(u-r)[three].argmax(1)]=False
    x=np.where(on0,2*r,2*np.floor(u)+1).clip(1,2**(D+1)-1).astype(np.int64); k=np.zeros(n,np.int64); st=np.zeros(n,int); p=np.zeros(n,int)   # doubled places: even = on a plane
    for l in range(D):
        size=2**(D+1-l); h=size//2; m=x%size; b=(m>=h).astype(int); on=m==h; a0,b0,c0=b.T; f=lambda p:np.where(p==0,2*b0+c0,np.where(p==1,a0+2*c0,2*a0+b0)); new=np.zeros(n,np.int64); s2,p2=st.copy(),p.copy(); no=on.sum(1)
        g=(st==0)&(no==0); new[g]=(4*a0+2*b0+c0)[g]
        g=(st==0)&(no==1); q=on.argmax(1); new[g]=(8+4*q+f(q))[g]; s2[g]=1; p2[g]=q[g]
        g=(st==0)&(no>=2); d=(~on).argmax(1); new[g]=(20+2*d+b[i,d])[g]; s2[g]=2; p2[g]=d[g]
        on2=on.copy(); on2[i,p]=False; mid=on2.any(1); g=(st==1)&~mid; new[g]=f(p)[g]; g=(st==1)&mid; q=on2.argmax(1); d=3-p-q; rk=np.array([[0,0,1],[0,0,1],[0,1,0]])[p,d.clip(0,2)]; new[g]=(4+2*rk+b[i,d.clip(0,2)])[g]; s2[g]=2; p2[g]=d[g]
        g=st==2; new[g]=b[i,p][g]; k=k<<5|new; st,p=s2,p2
    return k
Q={n:orient((load(n)@frame(n).T-(np.array(CUBE[n][0])-CUBE[n][1]/2))/CUBE[n][1],*WAY[n]) for n in CUBE}
V=Q["locus-piece"]-.58/158.1; N=len(V); g=np.linspace(0,N-1,100000).astype(int); I=pairs(len(g)); u=V[g]*32; print("LOCUS plain boxes, same shift %.4f | insides then walls %.4f"%(bad(morton(V[g],5),I),bad(wall(u,5,.6/4.94),I)))
for n,t0,w in (("locus-piece",253950,2),("dual",585900,2)):
    s=CUBE[n][1]; T=Q[n][t0:]; o=(.58/s if n[0]=="l" else 0); y=(T-.5-o)*s; near=np.abs(y).argmin(1); ok=np.abs(y).min(1)<w; k=near[ok]; I=pairs(len(k)); print(n,"tail: planes first, second, third in that order: %.4f wrong"%bad(k,I))
    for p in range(3):
        X=(T[ok&(near==p)]-.5>0).astype(int); r=[z for z in range(3) if z!=p]; I=pairs(len(X)); print("   plane %d, %d points: %s slower %.4f wrong | %s slower %.4f wrong"%(p,len(X),"abc"[r[0]],bad(X[:,r[0]]*2+X[:,r[1]],I),"abc"[r[1]],bad(X[:,r[1]]*2+X[:,r[0]],I)))
V=Q["fend-rest"]; k=morton(V,1); print("fend-rest, order of boxes inside each big box (groups of 50 points)")
for o in range(5):
    X=V[k==o]; b=(X*4).astype(int)&1; q=b@[4,2,1]; m=[np.bincount(q[i:i+50],minlength=8).argmax() for i in range(0,len(q)-49,50)]; print("   box",o,len(X),"".join(str(z) for j,z in enumerate(m) if j==0 or z!=m[j-1]))
