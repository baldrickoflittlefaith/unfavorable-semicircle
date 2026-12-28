"""waves.py REPO WORK TUNES : saves the part of LOYAL under the preview and the preview, lined up (la.npy, lb.npy in WORK), and draws a first look"""
import sys,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
exec(open(sys.argv[1]+'/analysis/mnat-round20/loyal20b.py').read().split("print('sides of LOYAL")[0])
from scipy.signal import spectrogram
y=fast(L)[:,0]; X=pv.sum(1); k,s=lag(y,X); n=min(len(X),len(y)-k); a=y[k:k+n]*s; b=X[:n]; np.save(W+'/la.npy',a); np.save(W+'/lb.npy',b)
c=np.clip(b/b.std()*30,-1,1)
f_,ax=plt.subplots(5,1,figsize=(18,24),facecolor='#0c0c0c')
for q,x,m,t0,t1 in((ax[0],b,4000,0,12),(ax[1],a,4000,0,12),(ax[2],c,4000,0,12)):
    F,T,Z=spectrogram(x[int(t0*r):int(t1*r)],r,nperseg=2048,noverlap=1536); Z=10*np.log10(Z+1e-13); kk=F<m; q.imshow(Z[kk][::-1],aspect='auto',extent=(t0,t1,0,m),cmap='magma',vmin=np.percentile(Z[kk],25),vmax=np.percentile(Z[kk],99.8)); q.tick_params(colors='w')
i=int(5*r); w=600; t=np.arange(w)/r*1000
for q,j in((ax[3],i),(ax[4],i+9*r)):
    q.plot(t,b[j:j+w]/b.std()/3,c='#60b0ff'); q.plot(t,a[j:j+w],c='#e08040',lw=.8); q.set_facecolor('#0c0c0c'); q.tick_params(colors='w')
plt.tight_layout(); plt.savefig(W+'/lk.png',dpi=60)
