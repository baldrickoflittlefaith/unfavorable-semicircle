# ADDED AFTER check 3 failed on the beat, so it is a lead and not one of the marks.
# Does the pattern of pitches (65-1100 Hz, quarter-tone steps) come back after a fixed time?  Each half of the file is done
# on its own; a real beat must show the same times in both.  usage: python3 -I repeat.py NAME.f32 ... needs scipy
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,song
from scipy import signal as sg
from scipy.ndimage import gaussian_filter1d as gf
hop=64*16/44100
def pattern(b,lo,hi):
    y=sg.resample_poly(b,1,16); f,t,Z=sg.stft(y,44100/16,nperseg=512,noverlap=512-64,nfft=4096); P=np.abs(Z)**2; n=12*np.log2(np.maximum(f,1)/440)
    C=np.array([P[(n>=a-.25)&(n<a+.25)].sum(0) for a in np.arange(12*np.log2(lo/440),12*np.log2(hi/440),.5)]); C=np.log(C+1e-6*C.mean()+1e-9)
    C-=C.mean(0); C=gf(C,3,axis=1)-gf(C,int(1.5/hop),axis=1); return C
def ac(C):
    L=np.arange(1,int(6/hop)); return L*hop,np.array([(C[:,l:]*C[:,:-l]).sum() for l in L])/(C*C).sum()
if __name__=='__main__':
    for p in sys.argv[1:]:
        n=os.path.basename(p)[:-4]; x=np.fromfile(p,'f4'); b=song.sides(x,'LOVE' in n)
        for lo,hi in((65,1100),(65,120),(180,600)):
            C=pattern(b,lo,hi); h=C.shape[1]//2; t,a=ac(C[:,:h]); _,c=ac(C[:,h:]); k=t>.3; pk=lambda v:[round(float(t[i]),2) for i in sorted((j for j in sg.find_peaks(v,distance=6)[0] if t[j]>.3),key=lambda j:-v[j])[:5]]
            g=np.random.default_rng(1); real=np.corrcoef(a[k],c[k])[0,1]; Q=[]
            H=C[:,h:]; m=43; w=H.shape[1]//m
            for _ in range(200): Q.append(np.corrcoef(a[k],ac(np.concatenate([H[:,i*m:(i+1)*m] for i in g.permutation(w)],1))[1][k])[0,1])
            print(n,'%d-%d Hz'%(lo,hi),'halves agree %.2f, best of 200 shuffles in 1 s pieces %.2f'%(real,max(Q)),'| first half',pk(a),'second',pk(c),'height %.2f'%c[k].max(),flush=True)
