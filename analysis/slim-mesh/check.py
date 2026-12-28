"""Second route: inside.csv + the older remesh.py + the videos. Imports nothing from this folder.   nice PYTHON -B analysis/slim-mesh/check.py"""
import sys,glob,subprocess,itertools,numpy as np; sys.path.insert(0,"analysis/blender-remesh"); import remesh as RM
I=np.loadtxt("analysis/slim-mesh/inside.csv",delimiter=",",skiprows=1,dtype=int); G=np.zeros((34,)*3,bool); G[tuple(I.T)]=True
f=lambda p:np.where(G[tuple(np.clip(np.rint(np.asarray(p)*32).astype(int),0,33).transpose(-1,*range(np.ndim(p)-1)))],-1.,1.)
r=RM.remesh(f,5,"blocks",1.0,box=(np.zeros(3),np.ones(3))); V,Q=np.asarray(r[0]),np.asarray(r[1]); print("remesh.py writes",len(V),"corners and",len(Q),"squares")
c=np.loadtxt("analysis/slim-mesh/corners.csv",delimiter=",",skiprows=1,dtype=int); q=np.loadtxt("analysis/slim-mesh/squares.csv",delimiter=",",skiprows=1,dtype=int)[:,1:]
W=np.rint(V*32-.5).astype(int); print("corners in the same order:",bool(len(W)==len(c) and (W==c[:,1:]).all())); t=[int((np.roll(q,-i,1)==Q).all(1).sum()) for i in range(4)]; print("squares equal to ours at the same place in the list, by turn of the first corner:",t,"with either turn:",int(np.any([(np.roll(q,-i,1)==Q).all(1) for i in range(4)],0).sum())); u=q[:,::-1]; print("the same with the squares run round the other way:",[int((np.roll(u,-i,1)==Q).all(1).sum()) for i in range(4)],"of",len(Q))
def frames(p,n=21600): 
    a=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-fps_mode","passthrough","-vf","crop=16:16,scale=1:1:flags=area,format=rgb24","-f","rawvideo","-"],capture_output=True,check=True).stdout,np.uint8).reshape(-1,3); return a[:n].astype(float)
S=np.concatenate([frames(glob.glob(f"archive-org/unfavorablesemicircle_201912/youtube2/*SLIM {i}-*.webm")[0]) for i in range(4)]); D=frames(glob.glob("one-offs/second-channel/*DIAGONAL-*.webm")[0],10**9); P=3*len(Q); rng=np.random.default_rng(1); print("round",P,"frames; SLIM",len(S),"DIAGONAL",len(D))
def pairs(L):
    o=np.argsort(L,kind="stable"); s=L[o]; a,b=o[:-1][s[1:]==s[:-1]],o[1:][s[1:]==s[:-1]]; return a,b
def dist(X,L,start,n):
    a,b=pairs(L); d=[]
    for k in range(n): x,y=a+start+k*P,b+start+k*P; ok=(x<len(X))&(y<len(X)); d.append(np.linalg.norm(X[x[ok]]-X[y[ok]],axis=1))
    return d
L=Q[:,[2,1,3]].ravel(); d=dist(S,L,2,6); print("corners 3, 2, 4 of remesh.py, list from frame 2: median distance of frames that should show one corner, by round:",[round(float(np.median(x)),1) for x in d],"all",round(float(np.median(np.concatenate(d))),1),"under 3 levels",round(float((np.concatenate(d)<3).mean()),3))
for s in (0,1,3,5,32,3002): x=np.concatenate(dist(S,L,s,5)); print("   list from frame",s,"median",round(float(np.median(x)),1),"under 3 levels",round(float((x<3).mean()),3))
z=[]
for p in itertools.permutations(range(4),3): x=np.concatenate(dist(S,Q[:,p].ravel(),2,6)); z.append((round(float(np.median(x)),1),round(float((x<3).mean()),3),"".join(str(i+1) for i in p)))
print("the 24 choices of three corners (median, share under 3, corners):",sorted(z)); print("DIAGONAL with SLIM's list from frame 2, 5, 32, 302, 3002: medians",[round(float(np.median(np.concatenate(dist(D,L,s,2)))),1) for s in (2,5,32,302,3002)])
