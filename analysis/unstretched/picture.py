"""picture.py WORK OUT.png : FORM 2, restored, drawn as rows of dots, one dot per sample (or per 8 samples). Black = low, white = high."""
import sys; import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
x=np.load(sys.argv[1]+'/form2.npy')[0]; SR=44100; g=lambda a: np.clip(a/1.7+.5,0,1)
def slices(t0,first,size,ks,roll,cols):
    L=size*size*8; a0=int(t0*SR)+first*size*8; F=[np.pad(np.roll(g(x[a0+k*L:][:L].reshape(size,size,8)[:,:,0]),roll,1),2,constant_values=1) for k in ks]; return np.vstack([np.hstack(F[i:i+cols]) for i in range(0,len(F),cols)])
big=slices(494,48+26,128,[0,2,4,6,9,12,16,20,24,28,32,36,38,40,41,42],64,8); small=slices(459.95,22,64,list(range(0,44,3))[:15]+[43],32,16)
a=x[int(100*SR):int(113.6*SR)]; h=len(a)//2048; grid=g(a[:h*2048].reshape(h,2048))
fig,ax=plt.subplots(3,1,figsize=(13,9.6),height_ratios=[big.shape[0]/big.shape[1],small.shape[0]/small.shape[1],grid.shape[0]/grid.shape[1]],facecolor='white')
for q,(im,t) in zip(ax,((big,'8:14 to 10:28 of the restored sound, 128 dots wide, 8 samples to a dot. 16 of about 45 slices, in order'),(small,'7:40 to 8:13, 64 dots wide, 8 samples to a dot. The same kind of slices at half the size'),(grid,'1:40 to 1:53, 2,048 dots wide, one sample to a dot. A pattern that repeats every 512'))): q.imshow(im,cmap='gray',vmin=0,vmax=1,interpolation='antialiased',aspect='auto'); q.set_title(t,loc='left',fontsize=11,color='#191919'); q.axis('off')
fig.tight_layout(h_pad=1.5); fig.savefig(sys.argv[2],dpi=110)
