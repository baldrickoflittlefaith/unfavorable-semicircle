# every template at every speed 0.25-4x (0.5% steps) against every non-character clip outside season 20; args ROOT shard n
import sys,pickle; sys.path.insert(0,sys.argv[1]); from lib import *
sr=8000; N0=1<<17; sh,ns=int(sys.argv[2]),int(sys.argv[3])
K=[];X=[]
for l in open(R+"/files.tsv"):
    o,ch,p=l.rstrip("\n").split("\t"); nm=os.path.basename(o)[:-4]
    if not any(q in nm for q in ("RESQEN","ZUFCHO","SQEN","LONE","CREM","FOLD","HULL","UPRIGHT","RECOVER","CRIMP","LANYARD","LOVE","WINGSET","RETIO","PER-","QUOT","BRILL B","T52oX","BRING-XmpxptOVfi4.webm")): continue
    ch=int(ch); import subprocess; a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-map","0:a:0","-ar","8000","-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,ch).astype(float)
    cs=[("M",a[:,0])] if ch==1 or abs(a[:,0]-a[:,-1]).max()<1e-3 else [("L",a[:,0]),("R",a[:,1])]
    for c,y in cs:
        for s in range(0,len(y),14*sr):
            if len(y[s:s+16*sr])>.3*sr and y[s:s+16*sr].std()>1e-5: K.append((nm,c,s/sr)); X.append(y[s:s+16*sr])
F0=[(np.fft.rfft(np.pad(t,(0,2*sr-len(t)%1)) ,1<<16),len(t)) for t in templates(sr)]
sp=np.exp(np.arange(np.log(.25),np.log(4),.006))[sh::ns]; out=[]
for v in sp:
    n=int(round((1<<16)/v/2))*2; TT=[]
    for F,l in F0:
        G=np.zeros(n//2+1,complex); m=min(len(F),len(G)); G[:m]=F[:m]; t=np.fft.irfft(G,n)[:int(l/v)]; TT.append(({q:np.fft.rfft(t,q) for q in (1<<16,1<<17)},len(t)))
    for j,x in enumerate(X):
        N=1<<16 if len(x)+.6*sr/v<1<<16 else N0
        for w in(0,1):
            C=Chunk(x,N,sr,(90*v,min(1700*v,3900)),w,max(len(x)-int(.2*sr),1))
            for i,(F,l) in enumerate(TT):
                q=C.ncc(F[N],l); a=int(q.argmax()); out.append((j,w,i,v,a/sr,q[a]))
np.save(R+f"/out_shortspeed_{sh}.npy",np.array(out,np.float32)); pickle.dump(K,open(R+"/shortspeed_keys.pkl","wb"))
