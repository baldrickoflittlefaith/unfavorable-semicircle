import sys,glob; sys.path.insert(0,sys.argv[1]); from lib import *
from PIL import Image
sr=4000; x=np.fromfile(glob.glob(R+"/pcm/*49999-D9*")[0],np.int16).reshape(-1,2).astype(float); L,Ri=x[:,0],x[:,1]
print("rms windows L",[(t,int(L[t*sr:(t+1)*sr].std()),int(Ri[t*sr:(t+1)*sr].std())) for t in range(96,114)])
N=1<<18; seg=L[int(101.7*sr):int(103.2*sr)]
for nm,c in(("L",L),("R",Ri)):
    for st in(80,600,970,1150):
        C=Chunk(c[st*sr:st*sr+60*sr],N,sr,(90,1700),0,60*sr); r=C.ncc(np.fft.rfft(seg,N),len(seg)); r=r[:59*sr]
        o=[]
        for _ in range(4): i=int(r.argmax()); o.append((round(st+i/sr,2),round(float(r[i]),2))); r[max(0,i-2000):i+2000]=0
        print("L word vs",nm,st,o)
def spec(a,h=20,w=200): 
    n=(len(a)-w)//h; P=np.abs(np.fft.rfft(np.stack([a[i*h:i*h+w]*np.hanning(w) for i in range(n)]),512))[:,:230]; P=20*np.log10(P+1); P-=np.median(P,0); return np.uint8(np.clip(P*5,0,255)).T[::-1]
ims=[]
for t in(100.5,629.2,995.8): ims+=[spec(L[int(t*sr):int((t+10)*sr)]),spec(Ri[int(t*sr):int((t+10)*sr)])]
W=min(i.shape[1] for i in ims); Image.fromarray(np.concatenate([i[:,:W] for i in ims])).save(R+"/b49.png")
