import numpy as np
Z=np.load('clips.npz')
for k,a,b in(('425f50ca',108000,122000),('a77b5c54',68000,82000)):
    x=Z[k][1600:].astype(float);v=x-np.median(x[a:b]);s=np.sign(v)
    print(k,'row agreement at lag, by thousand bytes')
    for t in range(a,b,768):
        w=s[t:t+768];print(t,[(L,round(float((w*s[t+L:t+L+768]).mean()),2)) for L in(3,24,48,96,144,192)],'mean sign %.2f'%w.mean(), 'by byte mod 3',[round(float(s[t+j:t+768:3].mean()),2) for j in range(3)])
