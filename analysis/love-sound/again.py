# ADDED AFTER check 3, a lead: do parts of the sound come back later?  1: the same wave (a loop or sample).  2: the same pattern
# of pitches (a tune played again).  usage: python3 -I again.py NAME.f32 ...   needs scipy
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,song,repeat
from scipy import signal as sg
for p in sys.argv[1:]:
    n=os.path.basename(p)[:-4]; b=song.sides(np.fromfile(p,'f4'),'LOVE' in n); y=sg.resample_poly(b,1,16); sr=44100/16
    y=sg.sosfiltfilt(sg.butter(4,[60,900],'band',fs=sr,output='sos'),y); N=len(y); best=[]
    for s in range(0,N-int(4*sr),int(2*sr)):
        q=y[s:s+int(4*sr)]; c=sg.correlate(y,q,'valid',method='fft'); e=np.sqrt(np.convolve(y*y,np.ones(len(q)),'valid')*(q@q))+1e-9; c=c/e; c[max(0,s-int(2*sr)):s+int(2*sr)]=0
        k=int(np.abs(c).argmax()); best.append((abs(float(c[k])),s/sr,k/sr))
    print(n,'same wave, best three of',len(best),[('%.2f'%a,'%.1f s at %.1f s'%(u,v)) for a,u,v in sorted(best)[::-1][:3]])
    C=repeat.pattern(b,180,600); hop=repeat.hop; m=int(8/hop); T=C.shape[1]; out=[]
    for s in range(0,T-m,int(2/hop)):
        q=C[:,s:s+m]; v=np.array([(q*C[:,k:k+m]).sum()/np.sqrt((q*q).sum()*(C[:,k:k+m]**2).sum()) if abs(k-s)>m else np.nan for k in range(0,T-m)])
        k=int(np.nanargmax(v)); out.append((float(v[k]),s*hop,k*hop,(v[k]-np.nanmean(v))/np.nanstd(v)))
    print('   same pattern, best six of',len(out)); [print('      %.2f  %.1f s comes back at %.1f s (%.2f later)  %.1f sd'%(a,u,v,v-u,z)) for a,u,v,z in sorted(out)[::-1][:6]]
