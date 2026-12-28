"Four short tests: RAPID's bar, FOLD's rhythm, LANYARD's beat, BRING's line at 258 Hz. Run from the project folder."
import numpy as np, subprocess, resource
from scipy.signal import butter,sosfiltfilt
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30));rng=np.random.default_rng(1)
def wave(f):return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","one-offs/second-channel/"+f,"-f","f32le","-ac","1","-ar","44100","-"],stdout=subprocess.PIPE).stdout,np.float32)
R=np.fromfile("viewer/composites/one-offs/rapid.rgb",np.uint8).reshape(-1,3)[1:].reshape(500,500,3)[...,0].astype(float)
def steps(r0,r1,b=None):
    q=(R if b is None else b)[r0:r1,1:77];o={}
    for s in range(-64,65):
        u,v=(q[1:,:76-s],q[:-1,s:]) if s>=0 else (q[1:,-s:],q[:-1,:76+s]);o[s]=np.abs(u-v).mean()
    return o
for n,(a,b) in {"rows 0 to 22":(0,23),"rows 0 to 11":(0,12),"rows 11 to 22":(11,23),"rows 23 to 45":(23,46)}.items():
    o=steps(a,b);k=sorted(o,key=o.get);print("RAPID",n,"best steps",[(x,round(o[x],1)) for x in k[:4]],"rank of 55:",k.index(55)+1,"median %.1f"%np.median(list(o.values())))
z=0
for _ in range(1000):
    p=R.copy();p[:23]=R[rng.permutation(23)];z+=min(steps(0,23,p).values())<=min(steps(0,23).values())
print("  rows 0 to 22 in 1,000 random orders: as good at any step in",z)
F=np.fromfile("viewer/composites/one-offs/fold.rgb",np.uint8).reshape(-1,3).astype(int);m=((F.max(1)>25)&(F.min(1)<230)).astype(float);m=m[1:]
def rhythm(x):
    T=np.arange(20,61,.1);n=np.arange(len(x));w=np.convolve(x,np.ones(101)/101,"same");e=x-w
    P=[sum(abs((e*np.exp(2j*np.pi*n*h/t)).sum())**2 for h in (1,2)) for t in T];i=int(np.argmax(P));return P[i]/ (e**2).sum()/len(x)*1e3,T[i]
s0=rhythm(m);c=0
for _ in range(500):
    p=m.copy()
    for i in range(0,len(p),100):p[i:i+100]=rng.permutation(p[i:i+100])
    c+=rhythm(p)[0]>=s0[0]
print("FOLD: %d marked frames, best distance %.1f, as strong in %d of 500 orders shuffled in blocks of 100; halves: %.1f and %.1f"%(m.sum(),s0[1],c,rhythm(m[:554])[1],rhythm(m[554:])[1]))
w=wave("♐LANYARD-s-H9-8YWU9c.mp4");hop=441
B=[np.log(np.maximum(np.convolve(sosfiltfilt(butter(4,b,"band",fs=44100,output="sos"),w)**2,np.ones(882)/882,"same")[::hop],1e-9)) for b in ((40,150),(400,1000),(2000,3700))]
for nm,x in zip(("bass","400 to 1,000 Hz","2,000 to 3,700 Hz"),B):
    x=x-np.convolve(x,np.ones(501)/501,"same");x=x[300:-300];c=[float(np.corrcoef(x[k:],x[:-k])[0,1]) for k in range(1,1400)]
    print("LANYARD",nm,"likeness after 1 to 12 beats:",[round(max(c[int(round(66.6655*k))-3:int(round(66.6655*k))+2]),2) for k in range(1,13)])
w=wave("♐BRING-XmpxptOVfi4.webm");N=44100*2;f=44100/N
for nm in ("webm","mp4"):
    w=wave("♐BRING-XmpxptOVfi4."+nm);rail=np.abs(w)>.99;v=[]
    for i in range(0,len(w)-N,N):
        S=np.abs(np.fft.rfft(w[i:i+N]*np.hanning(N)))**2;k=int(round(258.398/f));v.append((rail[i:i+N].mean(),10*np.log10(S[k-1:k+2].max()/np.median(S[k-60:k+61]))))
    v=np.array(v);print("BRING",nm,"line at 258.4 Hz over its surroundings, dB: median %.1f, highest %.1f in a stretch with %.2f at the limit; stretches over 20 dB: %d of %d"%(np.median(v[:,1]),v[:,1].max(),v[v[:,1].argmax(),0],(v[:,1]>20).sum(),len(v)))
