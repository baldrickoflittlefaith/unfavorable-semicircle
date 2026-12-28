"""figures.py WORK : loyal-duet.png from the two waves that lk.py step of loyal20b saved (la.npy LOYAL turned over, lb.npy preview, 22,050 a second)"""
import sys,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.signal import spectrogram
W=sys.argv[1]; r=22050; a=np.load(W+'/la.npy'); b=np.load(W+'/lb.npy'); plt.rcParams.update({'text.color':'#e6e6e6','axes.labelcolor':'#e6e6e6','xtick.color':'#bbb','ytick.color':'#bbb','font.size':11})
f,x=plt.subplots(3,1,figsize=(11,10),facecolor='#0c0c0c',gridspec_kw={'height_ratios':[3,3,2]})
for q,s,t in((x[0],b,'Preview of the duet'),(x[1],a,'LOYAL, 12.106 times as fast')):
    F,T,Z=spectrogram(s[2*r:8*r],r,nperseg=2048,noverlap=1664); k=F<3500; Z=10*np.log10(Z[k]+1e-13); q.imshow(Z[::-1],aspect='auto',extent=(2,8,0,3500),cmap='magma',vmin=np.percentile(Z,30),vmax=np.percentile(Z,99.8)); q.set_title(t,loc='left'); q.set_ylabel('Hz'); q.set_xlabel('Seconds of the preview')
i=14*r; t=np.arange(600)/r*1000; q=x[2]; q.set_facecolor('#0c0c0c'); q.plot(t,b[i:i+600]/b.std()/3,color='#60b0ff',lw=1.6,label='Preview'); q.plot(t,a[i:i+600],color='#e08040',lw=1,label='LOYAL, turned over'); q.set_xlabel('Milliseconds'); q.set_ylabel('Height'); q.set_title('The two waves',loc='left'); l=q.legend(loc='lower right',facecolor='#1a1a1a',edgecolor='#444'); [z.set_color('#444') for z in q.spines.values()]
plt.tight_layout(); plt.savefig('loyal-duet.png',dpi=90,facecolor='#0c0c0c')
