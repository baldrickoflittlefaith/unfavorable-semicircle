"""X1 and X2 in CHECKS.txt. Usage: addition.py WORK"""
import numpy as np, sys
from scipy.signal import butter, sosfiltfilt, correlate, resample_poly, get_window
z=np.load(sys.argv[1]+'/cuts.npz'); FS=44100; LAG=[550,440,660,770,660,440]
bp=lambda x,lo,hi:sosfiltfilt(butter(4,[lo,hi],'band',fs=FS,output='sos'),x)
rng=[int(s*FS) for s in np.linspace(.2,1,20)]; rng=[-s for s in rng]+rng; tot=0; ctl=0
E=[45*2**(j/3) for j in range(20)]
def x1(a,b,l):
    n=0; o=[]
    for lo in E:
        p,q=bp(a,lo,lo*2**(1/3)),bp(b,lo,lo*2**(1/3)); c=np.abs(correlate(q,p,'full',method='fft'))/np.sqrt((p**2).sum()*(q**2).sum()); m=len(p)-1+l
        v=lambda s:c[m+s-330:m+s+331].max(); r=v(0); t=np.quantile([v(s) for s in rng],.95); n+=r>t; o.append(f'{r:.2f}/{t:.2f}')
    return n,' '.join(o)
for i in range(6):
    n,o=x1(z[f'a{i}'][:,0],z[f'b{i}'][:,0],LAG[i]); tot+=n; print('X1 pair',i+1,n,'of 20 over the line (match/line):',o)
print('X1 total',tot,'of 120')
for i in range(3): print('X1 MP4, sound',i+1,x1(z[f'a{i}'][:,0],z[f'm{i}'][:,0],1600))
# X2 at 11025 a second
d=lambda x:resample_poly(bp(x,40,4000),1,4)[9000:]; A=[d(z[f'a{i}'][:,0]) for i in range(6)]; B=[d(np.roll(z[f'b{i}'][:,0],-LAG[i])) for i in range(6)]
def mags(x,w,st): return np.log10(np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x,len(w))[st]*w))[:, max(1,int(60*len(w)/11025)):int(3500*len(w)/11025)]**2+1e-7)
def beat(p,q,P):
    P4=P/4; w=get_window('hann',int(2*P4)); e=min(len(p),len(q),int(14*11025)); st=np.arange(0,e-len(w),P4/6).astype(int)
    X,Y=mags(p,w,st),mags(q,w,st); K=np.ones(9)/9
    f=lambda M:M-np.apply_along_axis(lambda v:np.convolve(v,K,'same'),1,M)
    X,Y=f(X),f(Y); m=(X*Y).sum(1)/np.sqrt((X**2).sum(1)*(Y**2).sum(1)+1e-9); m=m-np.convolve(m,np.ones(13)/13,'same'); m=m[13:-13]
    k=np.arange(len(m)); return 2*abs((m*np.exp(-2j*np.pi*(st[13:-13]/P4))).sum())**2/(len(m)*(m**2).sum())
Ps=[]; P=512.
while P<22050: Ps.append(P); P*=1.005
Ps=np.array(Ps); R=np.array([[beat(p,q,P) for P in Ps] for p,q in zip(A,B)])
for n,s in [('pairs 1,3,5',R[[0,2,4]].mean(0)),('pairs 2,4,6',R[[1,3,5]].mean(0)),('all',R.mean(0))]:
    o=np.argsort(-s)[:6]; print('X2',n,'best beats, samples (strength):',[(round(float(Ps[j])),round(float(s[j]),3)) for j in o],'middle',round(float(np.median(s)),3))
for q in 2**np.arange(9,15): j=np.abs(Ps-q).argmin(); print('X2 beat',q,'all',round(float(R[:,j].mean()),3),'share of beats as strong',round(float((R.mean(0)>=R[:,j].mean()).mean()),3))
