#!/usr/bin/env python3
"""Do SQEN and RESQEN share a source? python3 -I sqen_pair.py A B   Correlates 10 ms level curves (total and >2 kHz) at all shifts and stretches, then in 5 s pieces, then the waves themselves."""
import sys,numpy as np; sys.path.insert(0,__file__.rsplit("/",1)[0]); from spec import load; from onoff import lev
A,B=[load(f,0,60,16000)[:,0].astype(float) for f in sys.argv[1:3]]; E=[lev(x) for x in(A,B)]
def z(v): return (v-v.mean())/(v.std()+1e-9)
def cc(a,b,mx=300):
    N=1<<14; r=np.fft.irfft(np.fft.rfft(z(a),N)*np.conj(np.fft.rfft(z(b),N)),N)/min(len(a),len(b)); r=np.concatenate([r[-mx:],r[:mx+1]]); k=int(r.argmax()); s=np.sort(r)[::-1]; return round(float(r[k]),3),(k-mx)/100,round(float(np.quantile(r,.99)),3)
for i,n in enumerate(("total",">2k")): 
    q=[(cc(E[0][i],np.interp(np.arange(0,len(E[1][i]),s),np.arange(len(E[1][i])),E[1][i])),round(s,3)) for s in np.arange(.97,1.0301,.002)]; print(n,"best (r, lag s, 99% of lags), stretch",max(q))
    print("  5 s pieces",[cc(E[0][i][k:k+500],E[1][i][k:k+500],150)[:2] for k in range(0,5000,500)])
def w(x,lo,hi): F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/16000); F[(f<lo)|(f>hi)]=0; return np.fft.irfft(F,len(x))
for lo,hi in((40,400),(300,1500),(1000,4000)):
    a,b=w(A,lo,hi),w(B,lo,hi); o=[]
    for k in range(0,50*16000,5*16000):
        p,q=a[k:k+80000],b[k:k+80000]; r=np.fft.irfft(np.fft.rfft(p,1<<18)*np.conj(np.fft.rfft(q,1<<18)))/np.sqrt((p@p)*(q@q)+1e-9); r=np.concatenate([r[-24000:],r[:24000]]); j=int(np.abs(r).argmax()); o.append((round(float(r[j]),2),round((j-24000)/16000,3)))
    print("wave",lo,hi,o)
