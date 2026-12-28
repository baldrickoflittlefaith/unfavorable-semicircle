"""overlap2.py WORK : two closer looks at the shared stretch of FORM 0 and 1, under 2,000 Hz.
1. where the two restorations differ, are they shifted against each other (the reader's path misread by a whole wave) or different?
2. cut before or after stretching: the two VIDEOS at every single shift near the right one, 47 places averaged. After: one shift gives nearly 1. Before: none does."""
import sys; import numpy as np; from scipy.signal import resample_poly; from scipy.fft import rfft,irfft,next_fast_len
W=sys.argv[1]; F=8820; S=5160; d=lambda x: resample_poly(x.astype('f4'),1,5)
def allshift(q,h): N=next_fast_len(len(h)+len(q)); r=irfft(np.conj(rfft(q,N))*rfft(h,N),N)[:len(h)-len(q)+1]; e=np.r_[0,np.cumsum(h*h)]; return r/np.sqrt((e[len(q):]-e[:-len(q)])*(q@q)+1e-9)
from scipy.signal import butter,sosfiltfilt; lp=lambda x: sosfiltfilt(butter(6,2000,fs=F,output='sos'),x)
A,B=[lp(d(np.load(f'{W}/form{i}.npy')[0])) for i in (0,1)]; m=9275495/5; m0=int(round(m)); T=[]
for t in range(0,686):
    q=B[t*F:(t+1)*F]; lo=m0+t*F-260; r=allshift(q,A[max(lo,0):lo+F+520]); i=int(r.argmax()); T.append((r[min(260,len(r)-1)],r[i],(i-260)*5))
T=np.array(T); np.save(W+'/overlap_blocks.npy',T); near=abs(T[:,2])<=5
print('1 s blocks: same place within 5 samples %.3f of them, middle score there %.3f; shifted by more %.3f, middle score there %.3f; best score of any block under 0.6: %.3f'%(near.mean(),np.median(T[near,1]),(~near).mean(),np.median(T[~near,1]),(T[:,1]<.6).mean()))
print('shifted blocks (second of FORM 1, shift in samples, score):',[(i,int(T[i,2]),round(T[i,1],2)) for i in np.flatnonzero(~near)][:70])
VA,VB=[lp(d(np.load(f'{W}/raw_form{i}.npz')['x'])) for i in (0,1)]; lag=int(round(9275495/1219.77*S/5)); s=0; n=0; one=[]
for t in range(20,2880,20): q=VB[t*F:(t+5)*F]; r=allshift(q,VA[t*F+lag-4000:t*F+lag+4000+5*F]); s=s+r; n+=1; one.append(r)
s=s/n; i=int(s.argmax()); print('videos, %d places of 5 s, one shift for all: best average %.3f at %d samples from the expected place; best at any one place %.3f'%(n,s[i],(i-4000)*5,max(r.max() for r in one)))
