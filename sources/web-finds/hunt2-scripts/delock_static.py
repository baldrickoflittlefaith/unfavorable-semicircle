import numpy as np
a=np.fromfile('/tmp/work/del.raw',np.uint8).reshape(-1,128,128,3).astype(float)[:,16:112,16:112]
m=a.mean((0,3))<70
for c,n in enumerate('RGB'):
    x=a[:,m,c];h=len(x)//2
    # correlation between frames >=20 s apart
    r=[np.corrcoef(x[i],x[j])[0,1] for i in range(5,len(x)-5,7) for j in range(i+20,len(x)-5,7)]
    print(n,'temporal sd',x.std(0).mean().round(1),'sd of mean picture',x.mean(0).std().round(1),'frame pairs 20 s+ apart, mean corr',np.mean(r).round(3),'halves corr',np.corrcoef(x[:h].mean(0),x[h:].mean(0))[0,1].round(3))
