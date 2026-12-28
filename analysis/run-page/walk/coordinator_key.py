"""Separate check of the chords in RUN: peaks 6 times over the local floor, 64 to 500 Hz, counted by note name.  keychk: python -B coordinator_key.py RUN.mp4 > coordinator_key.txt"""
import numpy as np,subprocess,sys
def load(a,b):
    r=subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",sys.argv[1],"-ac","1","-ar","4000","-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(r,np.float32)
N="C C# D D# E F F# G G# A A# B".split()
def chroma(x):
    n=8000;P=[]
    for i in range(0,len(x)-n,2000):
        P.append(np.abs(np.fft.rfft(x[i:i+n]*np.hanning(n),32000)))
    P=np.array(P);f=np.arange(P.shape[1])/8
    o=np.zeros(12);cents=[]
    for p in P:
        for k in range(int(64*8),int(500*8)):
            if p[k]==p[k-12:k+13].max():
                fl=np.median(p[max(0,k-160):k+160])
                if p[k]>6*fl:
                    m=69+12*np.log2(f[k]/440);o[int(round(m))%12]+=1;cents.append((m-round(m))*100)
    return o,np.array(cents)
sc=[0,2,4,5,7,9,11]
for a,b in ((10,45),(48,95),(95,140)):
    o,c=chroma(load(a,b));
    if o.sum()==0: print(a,b,"no peaks");continue
    q=[(o[[(k+s)%12 for s in sc]].sum()/o.sum(),N[k]) for k in range(12)]
    print(a,b,dict(zip(N,map(int,o))),"best keys",[(n,round(float(v),3)) for v,n in sorted(q,reverse=True)[:3]],"cents mean %.0f sd %.0f"%(c.mean(),c.std()))
