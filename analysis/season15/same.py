# waveform match of season 15 clips against every other clip (first 60k samples, best lag). usage: same.py noise.pkl
import sys,pickle,numpy as np
d=pickle.load(open(sys.argv[1],'rb'));q={m:(o,o['a'][:60000,0].astype('f8')) for m,o in d.items()}
N=131072;F={m:np.fft.rfft((x-x.mean())/(x.std()*np.sqrt(len(x))+1e-12),N) for m,(o,x) in q.items()};best=[]
for m,(o,x) in q.items():
    if 15 not in o['seasons']:continue
    r=[]
    for n,(p,y) in q.items():
        if n==m:continue
        c=np.fft.irfft(F[m]*np.conj(F[n]),N);i=int(abs(c).argmax());r.append((round(float(c[i]),3),n[:8],p['seasons'],p['sr'],i if i<N//2 else i-N))
    r.sort(key=lambda t:-abs(t[0]));print(m[:8],r[:2])
