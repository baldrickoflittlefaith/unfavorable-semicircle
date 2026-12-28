# the three 160-period clips drawn 160 samples per row (columns = successive stretches). usage: rows160.py noise.pkl out.png
import sys,numpy as np
from PIL import Image
exec(open(__file__.replace('rows160','dump')).read().split("if __name__")[0])
o=[]
for k,st,R,N in(('f47ccf3f',4200,900,4),('5e1085c4',2440,900,2),('6c5ca3fd',18600,900,1)):
    x=get(sys.argv[1],k)[st:,0];x=np.clip(x*127+128,0,255).astype('u1')
    for j in range(N):o.append(x[j*R*160:(j+1)*R*160].reshape(-1,160))
s=np.full((900,sum(a.shape[1]+6 for a in o)),90,'u1');q=0
for a in o:s[:a.shape[0],q:q+160]=a;q+=166
Image.fromarray(s).save(sys.argv[2])
