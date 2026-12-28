# picture of a decoded clip: brightness steps from the DC scan (x2) plus the refinement bit. usage: jview.py outprefix picture.png
import sys,pickle,numpy as np
from PIL import Image
r,ec,h=pickle.load(open(sys.argv[1]+'_dc.pkl','rb'));P=np.load(sys.argv[1]+'_refine.npy')
def val(b):
    n=b.index('0')
    if n==0:return 0
    v=int(b[n+1:],2);return v if v>>(n-1) else v-(1<<n)+1
n=len(r);miss=49152-n;print('blocks missing at the start %.2f'%(miss/3))
v=np.zeros(49152,int);v[miss:]=[val(b) for _,b in r];v=v.reshape(-1,3)   # counted back from the end
D=v.cumsum(0).reshape(128,128,3)*2+P
for c in range(3):print('YCbCr'[c],'levels',dict(zip(*[q.tolist() for q in np.unique(D[4:,:,c],return_counts=True)])))
nz=np.nonzero(v[:,0])[0];print([(int(i//128),int(i%128),int(v[i,0])) for i in nz])
Y=D[:,:,0].astype(float);lo,hi=np.percentile(Y[4:],[.5,99.5]);im=np.clip((Y-lo)/max(hi-lo,1),0,1)
Image.fromarray((im*255).astype('u1')).resize((512,512),0).save(sys.argv[2])
