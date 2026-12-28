"""Step 1. The filter from one half of the loop of ⊕BROTHER 16, tried on the other half and on the right side. python -B validate.py"""
from lib import *
b=low(16); r=decode(path("RATE"))[:,:230*SR]; S=1.132
def fast(c): u=resample_poly(r[c].astype(np.float32),1,4); fs=11025; n=len(u); t=np.arange(int(n/S/2)-8)*2*S; lp=sosfiltfilt(butter(8,2500,fs=fs,output="sos"),u); u4=resample_poly(lp,4,1); return np.interp(t*4,np.arange(len(u4)),u4).astype(np.float32)   # RATE played 1.132 times faster, at 5,512.5
q=[fast(0),fast(1)]; n=int(.45*FS); w=np.hanning(n); Z=4096; f=np.fft.rfftfreq(Z,1/FS)
def place(p,s): 
    p=p-p.mean(); L=sf.next_fast_len(len(s)+len(p),real=True); c=sf.irfft(sf.rfft(s,L)*sf.rfft(p,L).conj(),L)[:len(s)-len(p)]; e=np.cumsum(np.r_[0,s.astype(float)**2]); k=c/np.sqrt(np.maximum(e[len(p):-1]-e[:-len(p)-1],1e-9)[:len(c)]*(p@p)); i=abs(k).argmax(); return i,k[i]
bp=lambda x:sosfiltfilt(butter(4,[60,2200],"band",fs=FS,output="sos"),x)
def even(x):
    from scipy.signal import welch
    F,p=welch(x,FS,nperseg=1024); return bp(shape(x,lambda g:np.interp(g,F,1/np.sqrt(p+p.max()*1e-6))))
pos=[]
for c in (0,1):
    eb,eq=even(b[c]),even(q[c]); L=[]
    for t in np.arange(8,176,.45):
        a=int(t*FS)
        if b[c][a:a+n].std()<.01: continue
        i,k=place(eb[a:a+n],eq)
        if k>=.6: L.append((a,i,k,(t%15.4)<7.7))
    pos.append(L); print("side","LR"[c],"pieces laid at 0.6 or more:",len(L),"middle likeness %.3f"%np.median([l[2] for l in L]))
def est(L,c):
    N=A=B=0
    for a,i,_,_ in L: X=np.fft.rfft(q[c][i:i+n]*w,Z); Y=np.fft.rfft(b[c][a:a+n]*w,Z); N=N+Y*X.conj(); A=A+abs(X)**2; B=B+abs(Y)**2
    return N/A,abs(N)**2/A/B,B/A
def save(L,c,name): h,co,_=est(L,c); g=np.convolve(abs(h),np.ones(5)/5,"same"); np.savez(W/name,f=f,g=g,co=co); return g
train=[l for l in pos[0] if l[3]]; test=[l for l in pos[0] if not l[3]]; save(train,0,"H-half.npz"); save(pos[0],0,"H.npz")
for nm,L,c in (("left, other half of the loop",test,0),("right side",pos[1],1)):
    y=restore(b[c],"H-half.npz"); N=A=B=0; k0=[];k1=[]; Q=shape(q[c],lambda g:((g>40)&(g<2300))*1.); G=shape(b[c],lambda g:((g>40)&(g<2300))*1.)
    m=lambda u,v:float(np.corrcoef(u,v)[0,1])
    ey=even(y); eQ=even(Q); eG=even(G)
    white=lambda x:np.diff(x,append=0)
    for a,i,_,_ in L:
        k0.append((m(G[a:a+n],Q[i:i+n]),m(white(G)[a:a+n] if 0 else np.diff(G[a:a+n]),np.diff(Q[i:i+n])))); k1.append((m(y[a:a+n],Q[i:i+n]),m(np.diff(y[a:a+n]),np.diff(Q[i:i+n]))))
        X=np.fft.rfft(q[c][i:i+n]*w,Z); Y=np.fft.rfft(b[c][a:a+n]*w,Z); R=np.fft.rfft(y[a:a+n]*w,Z); N=N+Y*X.conj(); A=A+abs(X)**2; B=B+abs(Y)**2; 
        D=abs(R)**2+(D if a!=L[0][0] else 0); E=R*X.conj()+(E if a!=L[0][0] else 0)
    k0,k1=np.array(k0),np.array(k1); print("\n%s: %d pieces. likeness to RATE, middle: as posted %.3f, restored %.3f; steepness (high pitches count more): %.3f, %.3f; pieces that gained %d and %d"%(nm,len(L),np.median(k0[:,0]),np.median(k1[:,0]),np.median(k0[:,1]),np.median(k1[:,1]),(k1[:,0]>k0[:,0]).sum(),(k1[:,1]>k0[:,1]).sum()))
    print("  Hz      level against RATE dB: posted, restored | common part only, restored | coherence"); bad=[]
    for lo in range(100,2300,100):
        s=(f>=lo)&(f<lo+100)&~((f>430)&(f<490))&~((f>1120)&(f<1200)); d=lambda U:10*np.log10(U[s].sum()/A[s].sum()); cp=20*np.log10(abs(E[s].sum())/A[s].sum()); print("  %4d %7.1f %7.1f %7.1f %6.2f"%(lo,d(B),d(D),cp,(abs(N[s])**2/A[s]/B[s]).mean())); bad+=[lo] if abs(d(D))>=3 else []
    for lo,hi in ((430,490),(1120,1200)): s=(f>=lo)&(f<hi); print("  dip %d-%d %7.1f %7.1f %7.1f %6.2f"%(lo,hi,10*np.log10(B[s].sum()/A[s].sum()),10*np.log10(D[s].sum()/A[s].sum()),20*np.log10(abs(E[s].sum())/A[s].sum()),(abs(N[s])**2/A[s]/B[s]).mean()))
    print("  bands off by 3 dB or more after restoring:",bad)
