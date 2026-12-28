"UPRIGHT: from which moment of DELOCK does the pattern between the bars come? Run from the project folder."
import numpy as np, subprocess, glob, resource
from scipy.ndimage import gaussian_filter, distance_transform_edt, shift as sh
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30))
def fr(g,n):
    f=glob.glob(g)[0];b=subprocess.run(["ffmpeg","-v","error","-i",f,"-vf","scale=%d:%d"%(n,n),"-fps_mode","passthrough","-f","rawvideo","-pix_fmt","gray","-"],stdout=subprocess.PIPE).stdout
    return np.frombuffer(b,np.uint8).reshape(-1,n,n)
U=fr("one-offs/second-channel/*UPRIGHT*",50).astype(float);D=fr("one-offs/first-channel/*DELOCK*",100);print(len(U),"frames of UPRIGHT,",len(D),"of DELOCK")
def average(ix,R=None):
    "frames of UPRIGHT lined up by whole pixels and averaged"
    if R is None:R=U[ix].mean(0)
    for _ in range(3):
        o=[]
        for i in ix:
            best=max((np.corrcoef(np.roll(U[i],(a,b),(0,1))[5:-5,5:-5].ravel(),R[5:-5,5:-5].ravel())[0,1],a,b) for a in range(-4,5) for b in range(-4,5));o.append(np.roll(U[i],best[1:],(0,1)))
        R=np.mean(o,0)
    return R
E1=average(range(0,130,2));L1=average(range(170,350,2),E1)
def rep(a):
    x=a[:,5:-5,5:-5] if a.ndim>2 else a
    return {k:(round(float(np.corrcoef(a[k:].ravel(),a[:-k].ravel())[0,1]),2),round(float(np.corrcoef(a[:,k:].ravel(),a[:,:-k].ravel())[0,1]),2)) for k in (36,37,38,39,40,41,42)}
print("UPRIGHT against itself moved down / across, by pixels:",rep((E1+L1)/2))
s=.388
def weights(s,r):
    W=np.zeros((50,100));e=r+np.arange(51)/s
    for i in range(50):
        for k in range(int(np.floor(e[i])),int(np.ceil(e[i+1]))):W[i,k%100]+=(min(k+1,e[i+1])-max(k,e[i]))*s
    return W
ways={"as it is":lambda a:a,"turned 90":lambda a:np.rot90(a),"turned 180":lambda a:np.rot90(a,2),"turned 270":lambda a:np.rot90(a,3),"mirrored":lambda a:a[:,::-1],"mirrored, turned 90":lambda a:np.rot90(a[:,::-1]),"mirrored, turned 180":lambda a:np.rot90(a[:,::-1],2),"mirrored, turned 270":lambda a:np.rot90(a[:,::-1],3)}
seg=30;T=[D[i:i+seg].astype(float).mean(0) for i in range(0,len(D)-seg+1,seg)]       # one average for each second
bars=D[::10].max(0)>100;bars=distance_transform_edt(~bars)<4                              # bars of DELOCK and 3 pixels round them, at any time
hp=lambda a,m:a-gaussian_filter(np.where(m,a,0),2.5)/np.maximum(gaussian_filter(m.astype(float),2.5),1e-3)   # slow changes removed, bars ignored
def score(p,A,dr,dc,w=lambda a:a):
    Wr,Wc=weights(s,33+dr),weights(s,19+dc);q=Wr@w(p)@Wc.T;m=(Wr@w(bars.astype(float))@Wc.T)<.05
    return np.corrcoef(hp(q,m)[m],hp(A,m)[m])[0,1],m.sum()
off=[(a,b) for a in np.arange(-3,3.1,1) for b in np.arange(-3,3.1,1)]
for nm,A in (("early frames",E1),("late frames",L1),("both",(E1+L1)/2)):
    r=np.array([max(score(t,A,a,b)[0] for a,b in off[::1]) if 1 else 0 for t in T]);o=np.argsort(r)[::-1]
    print(nm,"best seconds of DELOCK:",[(int(i),round(float(r[i]),3)) for i in o[:6]],"best after second 3: %.3f, median %.3f; pixels used %d"%(r[4:].max(),np.median(r),score(T[0],A,0,0)[1]))
    b=o[0];pl=max(off,key=lambda z:score(T[b],A,*z)[0]);print("   place of the best:",pl,"; the same second in other directions:",{k:round(max(score(T[b],A,a_,b_,f)[0] for a_,b_ in off),2) for k,f in ways.items()})
