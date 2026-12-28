#!/usr/bin/env python3
"""Check weak copies. python3 -I hs_pieces.py DDR_DONE.mp4 'file|channel|time of the second half' ...   Six 80 ms pieces of the second half, bands 100-1000 and 1000-3500 Hz: correlation in place (+-2 ms) / share of other places within 4 s that do as well."""
import sys,numpy as np; sys.path.insert(0,__file__.rsplit("/",1)[0]); from spec import load,pick
R=8000
def bp(x,a,b): F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/R);F[(f<a)|(f>b)]=0;return np.fft.irfft(F,len(x))
z=load(sys.argv[1],0,2,R)[:,0].astype(float)
for j in sys.argv[2:]:
    f,c,t=j.split("|"); t=float(t); a0=max(0,t-2); y0=pick(load(f,a0,4.6,R),c).astype(float); print(f.rsplit("/",1)[1][:20],t)
    for lo,hi in((100,1000),(1000,3500)):
        y=bp(y0,lo,hi);u=bp(z,lo,hi);o=[]
        w=u[int(.72*R):int(1.19*R)]; full=np.correlate(y,w,"valid"); k0=int((t-a0)*R); k=k0-200+int(np.abs(full[max(0,k0-200):k0+200]).argmax()) if k0>=200 else int(np.abs(full[:k0+200]).argmax())
        for i in range(6):
            q=w[i*626:(i+1)*626]; r=np.abs(np.correlate(y,q,"valid")); cs=np.concatenate([[0],np.cumsum(y*y)]); r=r/np.sqrt((cs[626:]-cs[:-626])[:len(r)]*(q@q)+1e-9); p=k+i*626; v=r[max(0,p-16):p+17].max(); m=np.array([r[s:s+33].max() for s in range(0,len(r)-33,33)]); o.append("%.2f/%.3f"%(v,(m>=v).mean()))
        print("  ",lo,hi,*o)
