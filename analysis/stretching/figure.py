"""One picture of the marks. figure.py WORK OUT.png     needs WORK with the ordinary sounds"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from make import *; import real; from marks import *
from scipy.signal import butter,sosfiltfilt,resample_poly,get_window
W,OUT=sys.argv[1:3]; B,O,I,M='#257de0','#f47230','#191919','#666666'; J={}
for n,f,a,d,s in real.J: J.setdefault(n,(f,a,d,s))
get=lambda n,a=None,d=None: real.read(J[n][0],J[n][1] if a is None else a,d or J[n][2],J[n][3]); src=lambda n:np.load(f'{W}/{n}.npy')
plt.rcParams.update({'font.size':10,'axes.edgecolor':'#cccccc','axes.labelcolor':'#666666','xtick.color':M,'ytick.color':M,'text.color':I,'axes.spines.top':False,'axes.spines.right':False,'axes.titlesize':10.5,'axes.titlelocation':'left'})
fig,ax=plt.subplots(4,2,figsize=(13,14),facecolor='#ffffff'); [a.set_facecolor('#ffffff') for a in ax.flat]
def steps(x):                                                       # strength of an even grid of joins, by step
    st,C,L,E=copies(whiten(x)); v=C-np.convolve(np.pad(C,94,'edge'),np.ones(189)/189,'valid'); v=np.clip(v/v.std(),-4,4)*np.hanning(len(v)); N=1<<18; P=np.abs(rfft(v,N))**2; g=np.arange(3000,7000,4.); k=N*128/g; return g,np.array([P[int(q-3):int(q+4)].max() for q in k])/np.median(P[int(k.min()):int(k.max())])
def row(r,a,b,ta,tb):
    ax[r,0].set_title(ta); ax[r,1].set_title(tb)
y=codec(soundtouch(src('fdr')[:12*SR],14.9)[:60*SR],'aac',W).astype(float)
for a,x in ((ax[0,0],y),(ax[0,1],get('NEO',60,60))):
    g,p=steps(x); a.plot(g,p,color=B,lw=1.5); a.set_xlabel('distance between joins, samples'); a.set_ylabel('strength'); a.set_xticks([3000,4000,5160,6000,7000])
row(0,0,0,'CUT AND OVERLAP: a speech, SoundTouch method. Joins every 5,160 samples','NEO. Joins every 5,160 samples (the FORMs too)')
s=np.concatenate([np.clip(src('fdr')[:int(4*SR)]*8,-.8,.8),np.zeros(3*SR)]); y=codec(soundtouch(s,14.89),'aac',W)
for a,x in ((ax[1,0],y),(ax[1,1],get('NEO',440,12))):
    e=np.flatnonzero(np.abs(x)>.05)[-1]; q=x[e-int(2.2*SR):e+SR//3]; a.plot(np.arange(len(q))/SR-2.2,q,color=B,lw=.4); a.set_xlabel('seconds before the last sound'); a.set_ylim(-1.05*np.abs(q).max(),1.05*np.abs(q).max()); a.set_yticks([])
row(1,0,0,'The same speech with silence after it: shrinking bursts at the end',"NEO's end, at 7:29")
def corners(x):                                                     # strength of a steady distance between corners
    n=1<<17; S=[]
    for i in np.linspace(0,len(x)-n,10).astype(int):
        q=np.abs(np.diff(x[i:i+n],2)); q=q/(np.convolve(q,np.ones(2001)/2001,'same')+1e-7); P=np.abs(rfft((q-q.mean())*np.hanning(len(q)),n))**2; S.append(P/(median_filter(P,501)+1e-12))
    P=np.sort(S,0)[2]; k=np.arange(n//16,n//6); return n/k,P[k]
y=codec(plain(src('fdr'),8.82,'line')[:60*SR],'vorbis',W).astype(float)
for a,x in ((ax[2,0],y),(ax[2,1],get('HARVEST',7028,60))): a.plot(*corners(x),color=B,lw=1.5); a.set_xticks([6,7,8.82,10,12,14,16]); a.set_xlabel('distance between corners, samples'); a.set_ylabel('strength')
row(2,0,0,'POINTS JOINED BY STRAIGHT LINES: the speech. Corners every 8.82 samples','HARVEST. Corners every 8.82 samples, 5,000 a second')
def mags(x,w,st): return np.log10(np.abs(np.fft.rfft(frames(x,st,len(w))*w))[:,max(1,int(60*len(w)/11025)):int(3500*len(w)/11025)]**2+1e-7)
def beat(p,q,P):                                                    # as in analysis/limit-copies/addition.py
    P4=P/4; w=get_window('hann',int(2*P4)); e=min(len(p),len(q),14*11025); st=np.arange(0,e-len(w),P4/6).astype(int); K=np.ones(9)/9; f=lambda M:M-np.apply_along_axis(lambda v:np.convolve(v,K,'same'),1,M); X,Y=f(mags(p,w,st)),f(mags(q,w,st)); m=(X*Y).sum(1)/np.sqrt((X**2).sum(1)*(Y**2).sum(1)+1e-9); m=m-np.convolve(m,np.ones(13)/13,'same'); m=m[13:-13]; return 2*abs((m*np.exp(-2j*np.pi*(st[13:-13]/P4))).sum())**2/(len(m)*(m**2).sum())
so=butter(4,[40,4000],'band',fs=SR,output='sos'); d=lambda x:resample_poly(sosfiltfilt(so,x),1,4); G=np.unique(np.r_[np.geomspace(1000,5000,130),2048.]); rng=np.random.default_rng(5); lag=[550,440,660,770,660,440]
from real import P as ROOT; F=ROOT+'one-offs/second-channel/LIMIT-lWOQ1qEzM0c.webm'; T=[774.80,884.25,904.25,1051.10,1073.50,1251.40]; D=[15.35,15.10,18.15,15.35,17.10,15.65]; R=np.zeros((2,len(G)))
for i,(n,t,dd) in enumerate(zip(('saints','joy','greensleeves','robotvoice','alsavoice','fdr'),T,D)):
    x=src(n)[8*SR:8*SR+int(dd*SR/8)+4096]; p,q=[d(codec(paul(x,8,2048,rng),'vorbis',W).astype(float)) for _ in (0,1)]; R[0]+=[beat(p,q,g)/6 for g in G]
    p=d(real.read(F,t+.2,dd-.4,0)); q=d(real.read(F,t+.2+2317.2+lag[i]/SR,dd-.4,0)); R[1]+=[beat(p,q,g)/6 for g in G]
for a,r in zip(ax[3],R): a.plot(G,r,color=B,lw=1.5); a.set_xscale('log'); a.set_xticks([1000,2048,3000,5000],['1000','2048','3000','5000']); a.minorticks_off(); a.set_xlabel('beat, samples'); a.set_ylabel('strength'); a.set_ylim(0,.12)
row(3,0,0,'PAULSTRETCH: six sounds, two runs each. They agree best every 2,048 samples',"LIMIT's six repeats. The copies agree best every 2,048 samples")
for a in ax.flat: a.title.set_wrap(True)
fig.suptitle('Left: ordinary sounds we stretched. Right: the videos.',x=.01,ha='left',fontsize=14); fig.tight_layout(h_pad=2,rect=(0,0,1,.985)); fig.savefig(OUT,dpi=100)
