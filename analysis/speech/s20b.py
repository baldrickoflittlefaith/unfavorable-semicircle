import sys,csv,pickle,collections,glob; sys.path.insert(0,sys.argv[1]); from lib import *
O=pickle.load(open(R+"/nonchar.pkl","rb")); sr=4000; A,old,ids,path=pickle.load(open(S+"/clips.pkl","rb"))
x=np.fromfile(glob.glob(R+"/pcm/*DELOCK*")[0],np.int16).reshape(-1,2).mean(1); N=1<<21; C=Chunk(x,N,sr,(90,1900),0,len(x)); W=Chunk(x,N,sr,(90,1900),1,len(x))
seq=[r for r in csv.DictReader(open(S+"/hunt/videos.csv")) if r["season"]=="20"]; seq.sort(key=lambda r:int(r["order"])); P={}
for h in {r["audio_md5"] for r in seq}:
    t=resamp(A[h][:int(3.9*16000)],16000,sr); r=C.ncc(np.fft.rfft(t,N),len(t)); w=W.ncc(np.fft.rfft(t,N),len(t)); P[h]=(int(r.argmax())/sr,r.max(),int(w.argmax())/sr,w.max()); print(h[:8],[c["char"] for c in seq if c["audio_md5"]==h][:1],[round(float(q),3) for q in P[h]])
s=[round((P[r["audio_md5"]][0]-3.8)/5) if P[r["audio_md5"]][1]>.8 else -1 for r in seq]
print(len(s),s); print(sorted(collections.Counter(s).items())); print([(int(r["time_utc_epoch"])-int(seq[0]["time_utc_epoch"])) for r in seq])
T=templates(sr)
for nm,Q in(("raw",C),("white",W)):
    M=np.array([Q.ncc(np.fft.rfft(t,N),len(t)) for t in T]); print(nm,"char max per template",np.sort(M.max(1)).round(2))
    b=M.max(0).copy()
    for _ in range(14): i=int(b.argmax()); print(AL[M[:,i].argmax()],round(i/sr,2),round(float(b[i]),3),end=" | "); b[max(0,i-1200):i+1200]=0
    print()
    k=AL.index("I"); b=M[k].copy(); 
    for _ in range(6): i=int(b.argmax()); print("I @%.2f %.3f"%(i/sr,b[i]),end=" | "); b[max(0,i-1200):i+1200]=0
    print()
