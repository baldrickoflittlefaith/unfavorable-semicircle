import sys,glob; sys.path.insert(0,sys.argv[1]); from lib import *
z=np.load(glob.glob(R+"/out/ZUF*")[0])["ch"]; print("ZUFCHO hits",[("w" if p[0] else "r","MLRD"[int(p[1])],AL[int(p[3])],round(float(p[2]),2),round(float(p[4]),2),round(float(p[5]),2)) for p in z if p[4]>.3])
import pickle; O=pickle.load(open(R+"/nonchar.pkl","rb")); sr=4000
x=np.fromfile(glob.glob(R+"/pcm/*LOCK-P5*")[0],np.int16).reshape(-1,2).astype(float); pad=1<<23; FX=[np.fft.rfft(x[:,c],pad) for c in(0,1)]; N=1<<18
for k in("6c5ca3fd","f47ccf3f","2f4171f0"):
    c=resamp(O[k][4],16000,sr)[:16*sr]; P=abs(np.fft.rfft(c[:4*sr]))**2; f=np.fft.rfftfreq(4*sr,1/sr); print(k,"spectral share of top 10 bins %.2f, peak %.1f Hz"%(np.sort(P)[-10:].sum()/P.sum(),f[P.argmax()]))
    for dur in(1.5,3.9):
        w=int(dur*sr); e=np.cumsum(np.r_[0,c**2]); i=int((e[w:]-e[:-w]).argmax()); F=np.fft.rfft(c[i:i+w],N); res=[]
        for v in (np.exp(np.arange(np.log(66.5),np.log(69),.0003)) if k!="2f4171f0" else np.exp(np.arange(np.log(21.9),np.log(22.3),.0003))):
            n=int(pad/v/2)*2; 
            for ch in(0,1):
                G=np.zeros(n//2+1,complex); G[:n//2]=FX[ch][:n//2]; y=np.fft.irfft(G,n)[:int(len(x)/v)]; q=Chunk(y,N,sr,(60,1900),0,max(len(y)-w,1)).ncc(F,w); res.append((round(float(q.max()),3),round(v,3),"LR"[ch],round(q.argmax()/sr*v,1)))
        res.sort(reverse=True); print("  dur",dur,"start",round(i/sr,2),res[:5],"median",np.median([r[0] for r in res]).round(3))
