"""Marks under the bars: is the weak link between distant cells a trace of the video?   PY -B analysis/mnat-round15/marks_rival.py WORK > analysis/mnat-round15/marks_rival.txt    (CHECKS.txt, 3, second part)"""
import sys,subprocess,numpy as np; src=open("analysis/mnat-round15/marks_below.py").read().split("def middle")[0]; exec(src)
sys.path.insert(0,"analysis/sn-bars"); from extract import files; from itertools import combinations
def cells(s): 
    on=s[:,2:4]>60; Wd=np.where(on.any((1,2)),30-np.argmax(on.any(1)[:,::-1],1),0); ok=(Wd>=18)&(Wd<=20)&~(s[:,5:7]>60).any((1,2)); f=s[ok][:,2:4,:20]; return np.flatnonzero(ok),np.stack([f[:,0,0::2],f[:,0,1::2],f[:,1,0::2],f[:,1,1::2]],-1)
def sort(c,cen=None): v=c[:,1:9].reshape(-1,4); t=v[rng.permutation(len(v))[:30000]]; cen=min((kmeans2(t,K,minit="++",seed=z,iter=40) for z in range(8)),key=lambda q:((t-q[0][q[1]])**2).sum())[0] if cen is None else kmeans2(t,cen.copy(),minit="matrix",iter=40)[0]; d=((c[:,:,None]-cen)**2).sum(-1); return cen,d.argmin(-1),np.sqrt(d.min(-1))
def english(a,c,cen): M=len(a); rest=c-cen[a]; g=cen[np.resize(text,M*10).reshape(M,10)]+rest[rng.permutation(M)]; return ((g[:,:,None]-cen)**2).sum(-1).argmin(-1)
S={n:np.asarray(np.load(f"{W}/{n}.y.npy",mmap_mode="r")[:,37:50,:30],np.float32)/64 for n in("brother","rate","belt")}
one=[]
for f in files("brother"): a=np.frombuffer(subprocess.run(["nice","ffmpeg","-nostdin","-v","error","-threads","1","-i",str(f),"-map","0:v:0","-fps_mode","passthrough","-pix_fmt","yuv420p","-f","rawvideo","-"],stdin=subprocess.DEVNULL,stdout=subprocess.PIPE).stdout,np.uint8).reshape(-1,3750)[:,:2500].reshape(-1,50,50); one.append(a[1::30,37:50,:30].astype(np.float32))
S["brother, 2nd frame only"]=np.concatenate(one); cen0=None
for n,s in S.items():
    i,c=cells(s); cen,a,d=sort(c,cen0); cen0=cen if cen0 is None else cen0; b=a[:,1:9]; pairs={}
    for u in combinations(range(8),4):
        k=b[:,u]@(K**np.arange(4)); o=np.argsort(k,kind="stable")
        for z in range(1,7): p,q=o[:-z],o[z:]; w=(k[p]==k[q])&((b[p]!=b[q]).sum(1)<=2); pairs.update({(min(x,y),max(x,y)):1 for x,y in zip(p[w],q[w])})
    P=np.array(list(pairs)).reshape(-1,2); gap=i[P[:,1]]-i[P[:,0]]; print(f"{n}: {len(a)} full lines | pairs with at most 2 of 8 cells different {len(P)}: neighbours {(gap==1).sum()}, 2 or 3 apart {((gap>1)&(gap<4)).sum()}, further {(gap>3).sum()}; exact pairs {((b[P[:,0]]==b[P[:,1]]).all(1)).sum()}, further than 3 {(((b[P[:,0]]==b[P[:,1]]).all(1))&(gap>3)).sum()}")
    r=d.mean(1); m=np.argsort(r); h=len(a)//5; print("   link 1 to 5 apart, all:",links(a),"| English",links(english(a,c,cen)))
    q=m[:h]; print(f"   sharpest fifth ({h}):",links(a[q]),"| English, same lines",links(english(a[q],c[q],cen)),"| a random fifth",links(a[rng.permutation(len(a))[:h]]),flush=True)
