"""The marks in CHECKS.txt: left-over R0, Rc, R1 for each change, then test D. Usage: changes.py WORK"""
import numpy as np, sys
from scipy.signal import butter, sosfiltfilt, correlate, resample_poly, stft, fftconvolve
from scipy.linalg import solve_toeplitz
z=np.load(sys.argv[1]+'/cuts.npz'); FS=44100; FIT=[0,2,4]; TEST=[1,3,5]
bp=lambda x,lo,hi,fs=FS: sosfiltfilt(butter(4,[lo,hi],'band',fs=fs,output='sos'),x)
def left(p,q,M=6000):   # least left-over with one start time and one loudness (either sign)
    c=correlate(q,p,'full',method='fft'); m=len(p)-1; c=c[m-M:m+M+1]/np.sqrt((p**2).sum()*(q**2).sum()); k=np.abs(c).argmax(); return 1-c[k]**2,k-M,c[k]
A=[bp(z[f'a{i}'][:,0],40,4000) for i in range(6)]; B=[bp(z[f'b{i}'][:,0],40,4000) for i in range(6)]; M=[bp(z[f'm{i}'][:,0],40,4000) for i in range(3)]
R0=[left(a,b)[0] for a,b in zip(A,B)]; Rc=[left(a,b)[0] for a,b in zip(A,M)]; rc=float(np.mean(Rc))
print('R0  start time and loudness only:',np.round(R0,4)); print('Rc  MP4 against WebM, sounds 1-3:',np.round(Rc,4),'mean',round(rc,4))
print('A. R0 / Rc:',np.round(np.array(R0)/rc,1))
say=lambda n,R:print(f'{n}: left-over',np.round(R,4),' share explained',np.round((np.array(R0)-R)/(np.array(R0)-rc),4))
say('played backwards',[left(a[::-1],b,len(a)//2)[0] for a,b in zip(A,B)])
print('other side holds, dB against the loud side: copy 1',[round(float(10*np.log10((z[f"a{i}"][:,1]**2).sum()/(z[f"a{i}"][:,0]**2).sum()+1e-20))) for i in range(6)],'copy 2',[round(float(10*np.log10((z[f"b{i}"][:,1]**2).sum()/(z[f"b{i}"][:,0]**2).sum()+1e-20))) for i in range(6)])
# speed and steady drift: 40-400 Hz at 2205 a second, then the same numbers for all pairs
def lo(x): return resample_poly(bp(x,40,400),1,20)
a2=[lo(z[f'a{i}'][:,0]) for i in range(6)]; b2=[lo(z[f'b{i}'][:,0]) for i in range(6)]; r2=[left(p,q,300)[0] for p,q in zip(a2,b2)]
mm=[left(lo(z[f'a{i}'][:,0]),lo(z[f'm{i}'][:,0]),300)[0] for i in range(3)]
print('40-400 Hz only: R0',np.round(r2,4),'Rc',np.round(mm,4))
def warp(x,s,d):
    t=np.arange(len(x))-len(x)/2; h=len(x)/2; return np.interp(t*(1+s)+d*h*(t/h)**2+len(x)/2,np.arange(len(x)),x)
S=np.arange(-.01,.010001,4e-5); G=np.array([[left(warp(p,s,0),q,300)[0] for s in S] for p,q in zip(a2,b2)])
k=G[FIT].mean(0).argmin(); print(f'constant speed, fitted on 1,3,5: {S[k]*100:+.3f}% left-over on all six',np.round(G[:,k],4),'; best speed of each pair alone %',np.round(S[G.argmin(1)]*100,3),'left-over',np.round(G.min(1),4))
best=(9,)
for s in np.arange(-.004,.00401,1e-4):
    for d in np.arange(-.004,.00401,1e-4):
        v=np.mean([left(warp(a2[i],s,d),b2[i],300)[0] for i in FIT])
        if v<best[0]: best=(v,s,d)
print('speed and steady drift, fitted on 1,3,5:',np.round(best,5),'left-over on all six',np.round([left(warp(p,best[1],best[2]),q,300)[0] for p,q in zip(a2,b2)],4))
# finest line-up by spectrogram, then one filter of 100 ms
def sp(x,hop): f,t,Z=stft(x,FS,'hann',2048,2048-hop); return np.log10(np.abs(Z[2:186])**2+1e-7)
def lag(i,b):
    P,Q=sp(A[i],110),sp(b,110); P=P-P.mean(1,keepdims=True); Q=Q-Q.mean(1,keepdims=True); n=P.shape[1]; v=[]
    for k in range(-60,61): v.append((P[:,max(0,-k):n-max(0,k)]*Q[:,max(0,k):n-max(0,-k)]).sum()/np.sqrt((P**2).sum()*(Q**2).sum()))
    return (np.argmax(v)-60)*110,max(v)
L=[lag(i,B[i]) for i in range(6)]; print('finest line-up of the spectrograms, samples and match:',[(int(l),round(float(c),3)) for l,c in L],'| MP4',[(int(l),round(float(c),3)) for l,c in [lag(i,M[i]) for i in range(3)]])
d5=lambda x:resample_poly(x,1,5); a5=[d5(x) for x in A]; b5=[np.roll(d5(np.roll(b,-l)),0) for b,(l,_) in zip(B,L)]
def filt(ii,n):
    r=np.zeros(n); c=np.zeros(n)
    for i in ii:
        p,q=a5[i],b5[i]; m=len(p)-1; r+=correlate(p,p,'full',method='fft')[m:m+n]; c+=correlate(q,p,'full',method='fft')[m-n//2:m-n//2+n]
    r[0]*=1.0001; return solve_toeplitz(r,c)
def after(h,i):
    y=fftconvolve(a5[i],h)[len(h)//2:][:len(a5[i])]; return left(y,b5[i],1200)[0]
h=filt(FIT,882); say('one filter, 100 ms, fitted on 1,3,5',[after(h,i) for i in range(6)])
say('  most any filter could do, fitted on each pair itself, 300 ms',[after(filt([i],2646),i) for i in range(6)])
# free wander: every 0.2 s piece may choose its own delay within 50 ms and its own loudness
def wander(p,q,n=441,w=110):
    e=t=0
    for s in range(w,len(p)-n-w,n):
        u=p[s:s+n]; v=q[s-w:s+n+w]; c=np.correlate(v,u,'valid'); cs=np.r_[0,np.cumsum(v**2)]; en=cs[n:]-cs[:-n]; k=np.argmax(c**2/(en+1e-12)); e+=en[k]-c[k]**2/((u**2).sum()+1e-12); t+=en[k]
    return e/t
al=[np.roll(b,-round(l/20)) for b,(l,_) in zip(b2,L)]
print('free wander, 40-400 Hz, left-over: right place',np.round([wander(p,q) for p,q in zip(a2,al)],3),' 1 s off',np.round([wander(p,np.roll(q,2205)) for p,q in zip(a2,al)],3),' MP4',np.round([wander(a2[i],np.roll(lo(z[f'm{i}'][:,0]),-80)) for i in range(3)],3))
# D
E=[45*2**(j/3) for j in range(20)]; N=4096
def bands(p,q):
    f,_,P=stft(p,FS,'hann',N,N//2); _,_,Q=stft(q,FS,'hann',N,N//2); return f,P,Q
print('D. pair, bands (i) coherence above the 95% line, (ii) middle loudness difference dB, (iii) spread of cells dB')
for i in range(9):
    j=i%6 if i<6 else i-6; p=A[j]; q=np.roll(B[j],-L[j][0]) if i<6 else np.roll(M[j],-1600); f,P,Q=bands(p,q); hi=0; co=[]; dl=[]; nb=0
    for lo_ in E:
        m=(f>=lo_)&(f<lo_*2**(1/3))
        if not m.any(): continue
        a,b=P[m],Q[m]; ea,eb=(abs(a)**2).sum(),(abs(b)**2).sum()
        if ea<1e-4*(abs(P)**2).sum(): continue
        c=lambda k:abs((a*np.conj(np.roll(b,k,1))).sum())/np.sqrt(ea*eb); n=a.shape[1]; w=[c(k) for k in range(20,n-20)]
        nb+=1; hi+=c(0)>np.quantile(w,.95); co.append((round(float(c(0)),2),round(float(np.quantile(w,.95)),2))); dl.append(10*np.log10(eb/ea))
    g=(f>=40)&(f<4000); a,b=abs(P[g])**2,abs(Q[g])**2; keep=(a+b)>1e-3*np.median((a+b).max(0)); dd=10*np.log10((b[keep]+1e-12)/(a[keep]+1e-12)); keep2=(a+b)>1e-2*np.median((a+b).max(0)); d2=10*np.log10((b[keep2]+1e-12)/(a[keep2]+1e-12))
    print('pair' if i<6 else 'MP4 ',j+1,f'(i) {hi} of {nb}',co,f'(ii) {np.median(np.abs(dl)):.2f}, largest {np.abs(dl).max():.2f} (iii) {dd.std():.2f} on {keep.sum()} cells; stronger cells {d2.std():.2f}')
