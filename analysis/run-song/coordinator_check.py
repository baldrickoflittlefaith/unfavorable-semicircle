"""Separate check of RUN's 24 chords; shares no code with the other programs.   python -B analysis/run-song/coordinator_check.py RUN.mp4 > analysis/run-song/coordinator_check.txt
Mark, set before running: the listed root and kind (triad, 24 candidates) is the best of all 24 in at least 16 of 24 places, and the listed order fits better than all of 10,000 shuffled orders."""
import numpy as np,subprocess,sys
r=subprocess.run(["ffmpeg","-v","error","-ss","48.7","-t","97","-i",sys.argv[1],"-ac","1","-ar","4000","-f","f32le","-"],capture_output=True).stdout
x=np.frombuffer(r,np.float32); N="C Db D Eb E F Gb G Ab A Bb B".split()
A=["Gb","Ab","Gb","Fm"]; B=["Db","Ebm"]*2; S=A+B+B+A+A+A; T=4.03
def notes(c): k=N.index(c.rstrip("m")); return {k,(k+(3 if c.endswith("m") else 4))%12,(k+7)%12}
C=[n for n in N]+[n+"m" for n in N]; W=np.full((24,12),-3/9.)
for i,c in enumerate(C):
    for k in notes(c): W[i,k]=1
def chroma(a,b):
    s=x[int(a*4000):int(b*4000)]; n=1<<16; P=np.abs(np.fft.rfft(s*np.hanning(len(s)),n)); f=np.arange(len(P))*4000/n
    m=69+12*np.log2(np.maximum(f,1)/440); o=np.zeros(12)
    for q in range(39,72):                       # D#2 to B4: level on the note over the level a quarter-tone either side
        on=P[abs(m-q)<.2].max(); off=np.median(P[(abs(m-q)>.35)&(abs(m-q)<.65)]); o[q%12]+=np.log(on/off)
    return o-o.mean()
F=np.array([chroma(i*T+.3,(i+1)*T-.1) for i in range(24)])@W.T
best=[C[k] for k in F.argmax(1)]; I=[C.index(c) for c in S]; ok=sum(a==b for a,b in zip(best,S))
print("listed",S); print("found ",best); print("same root and kind:",ok,"of 24; listed chord among the best three:",sum(int((F[i]>F[i,I[i]]).sum()<3) for i in range(24)))
rng=np.random.default_rng(1); v=F[range(24),I].sum(); z=[F[range(24),rng.permutation(I)].sum() for _ in range(10000)]; print("fit of the listed order %.1f; shuffled orders: mean %.1f, highest %.1f, as good %d of 10000"%(v,np.mean(z),max(z),sum(q>=v for q in z)))
