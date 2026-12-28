import numpy as np
D='/tmp/work/hunt/pictures/'
T=np.load(D+'tab.npz');rgb=T['rgb'];se=T['season']
num=T['num'][se==99];X=rgb[se==99]
G=np.full((29274,3),np.nan);G[num]=X-X.mean(0);G=np.nan_to_num(G)
c=np.array([(G[:-w]*G[w:]).sum()/(G**2).sum() for w in range(1,2000)])
# local peak: c minus local median
for w in range(100,1999):pass
r=np.array([c[i]-np.median(c[max(0,i-25):i+26]) for i in range(len(c))]);o=np.argsort(-r[60:])[:12]+60
print([(int(k)+1,round(float(c[k]),2),round(float(r[k]),2)) for k in o])
