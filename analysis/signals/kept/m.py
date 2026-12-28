import sys,subprocess,numpy as np
def r(f,t): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(t),"-t","10","-i",f,"-map","0:a:0","-ac","2","-ar","8000","-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
R=[[r(f,t) for t in (0,3000,15000,28000)] for f in sys.argv[1:]]
for f,q in zip(sys.argv[1:],R):
    print(f[:12],[(x.std(0).round(5).tolist(),round(float((x[:,0]-x[:,1]).std()),5),round(float(np.corrcoef(x.T)[0,1]),2)) for x in q])
for q in R[1:]:
    o=[]
    for a,b in zip(R[0],q):
        for c in (0,1):
            A,B=np.fft.rfft(a[:,c]-a[:,c].mean(),1<<18),np.fft.rfft(b[:,c]-b[:,c].mean(),1<<18); k=np.fft.irfft(A*np.conj(B)); o.append(round(float(np.abs(k).max()/np.sqrt((a[:,c].var()*len(a))*(b[:,c].var()*len(b))+1e-12)),2))
    print(o)
