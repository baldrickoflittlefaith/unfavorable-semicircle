# every template at every speed 0.25-4x (0.5% steps) against every non-character clip outside season 20; args ROOT shard n
import sys,pickle; sys.path.insert(0,sys.argv[1]); from lib import *
O=pickle.load(open(R+"/nonchar.pkl","rb")); sr=8000; N0=1<<17; sh,ns=int(sys.argv[2]),int(sys.argv[3])
A,old,ids,path=pickle.load(open(S+"/clips.pkl","rb")); h=[k for k in A if k.startswith("8f19374a")][0]; O["8f19374a"]=("labelled 2",[20],6,"",A[h])
K=[k for k,v in O.items() if v[4].std()>1e-5]; X=[resamp(O[k][4][:int(15*16000)],16000,sr) for k in K]
F0=[(np.fft.rfft(np.pad(t,(0,2*sr-len(t)%1)) ,1<<16),len(t)) for t in templates(sr)]
sp=np.exp(np.arange(np.log(.25),np.log(4),.005))[sh::ns]; out=[]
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
np.save(R+f"/out_clipspeed_{sh}.npy",np.array(out,np.float32)); pickle.dump(K,open(R+"/clipspeed_keys.pkl","wb"))
