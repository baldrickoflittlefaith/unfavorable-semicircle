"""X3 in CHECKS.txt. Usage: control.py WORK"""
import numpy as np, sys
from scipy.signal import butter, sosfiltfilt, get_window
z=np.load(sys.argv[1]+'/cuts.npz'); FS=44100; so=butter(4,[40,4000],'band',fs=FS,output='sos'); bp=lambda x:sosfiltfilt(so,x)
w=get_window('hann',4096); K=np.ones(9)/9; SM=np.ones(13)/13
def res(x,s0,H=256):
    st=np.arange(s0,min(s0+14*FS,len(x)-4096),H); V=np.lib.stride_tricks.sliding_window_view(x,4096)
    M=np.concatenate([np.abs(np.fft.rfft(V[c]*w))[:,6:326] for c in np.array_split(st,8)]); M=np.log10(M**2+1e-7)
    return M-np.apply_along_axis(lambda v:np.convolve(v,K,'same'),1,M)
def beat(X,Y,step=8):
    n=min(len(X),len(Y)); X,Y=X[:n],Y[:n]; m=(X*Y).sum(1)/np.sqrt((X**2).sum(1)*(Y**2).sum(1)+1e-9); v=m-np.convolve(m,SM,'same'); v=v[13:-13]
    k=np.arange(len(v)); c=(v*np.exp(-2j*np.pi*k/step)).sum(); prof=[m[13:-13][(k%step)==j].mean() for j in range(step)]
    return 2*abs(c)**2/(len(v)*(v**2).sum()),prof
S0=36000+4096
for i in range(3):
    X=res(bp(z[f'a{i}'][:,0]),S0); Y=res(bp(z[f'm{i}'][:,0]),S0+1600); print('MP4 control, sound',i+1,'beat 2048: %.3f'%beat(X,Y)[0],'beat 1024: %.3f'%beat(X,Y,4)[0])
ok=0
for i in range(6):
    a,b=bp(z[f'a{i}'][:,0]),bp(z[f'b{i}'][:,0]); X=res(a,S0); Ls=np.arange(0,2048,64); r=[beat(X,res(b,S0+l)) for l in Ls]; s=np.array([q[0] for q in r]); k=s.argmax(); m0=[np.mean(q[1]) for q in r]
    d=np.abs((Ls-Ls[k]+1024)%2048-1024); far=s[d>=512].max(); ok+=far<s[k]/2
    print(f'pair {i+1}: best line-up {Ls[k]} samples, beat {s[k]:.3f}; strongest 512 or more away {far:.3f}; line-up with best average match {Ls[int(np.argmax(m0))]}; match through one block',np.round(r[k][1],2))
    print('    beat for each line-up:',' '.join(f'{v:.2f}' for v in s))
print('sharp in',ok,'of 6')
