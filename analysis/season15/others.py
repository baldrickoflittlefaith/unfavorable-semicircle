# which noise clips of ANY season carry the 28/68-byte record tables (lags 28,68 or 14,34)? usage: others.py noise.pkl
import sys,pickle,numpy as np
d=pickle.load(open(sys.argv[1],'rb'))
for m,o in d.items():
    a=o['a'].astype('f8');st=not(a.shape[1]==1 or abs(a[:,0]-a[:,1]).max()<1e-4);s=a.reshape(-1) if st else a[:,0]
    W=1500;b={}
    for i in range(0,min(len(s),120000)-W,750):
        v=s[i:i+W]
        if v.std()<.004:continue
        v=v-v.mean();ac=np.fft.irfft(abs(np.fft.rfft(v,4096))**2)[:400];ac=ac/ac[0]*W/(W-np.arange(400))
        for name,L in(('28',28),('68',68),('34',34)):
            side=max(ac[int(L*1.25)],ac[int(L*.8)],ac[int(L*1.5)-1]);sc=min(ac[L],ac[2*L])-side
            if ac[L]>.5 and ac[2*L]>.45 and ac[L]>=ac[L-1] and ac[L]>=ac[L+1] and sc>.3:b[name]=b.get(name,0)+1
    if 15 in o['seasons'] or b:print(m[:8],o['seasons'],o['label'],b)
print('clips checked',len(d))
