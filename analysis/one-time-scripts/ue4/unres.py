# undo the 5000 Hz -> 44100 Hz stereo resampling of 0ab8597b: unres.py noise.pkl out.npy
import sys,pickle,numpy as np
d=pickle.load(open(sys.argv[1],'rb'));a=[v for m,v in d.items() if m.startswith('0ab8597b')][0]['a'].astype('f8')
x=a*128+128
def samp(ph,r=8.82,n=None):
    t=np.arange(ph,38200,r);i=t.astype(int);f=(t-i)[:,None]
    # cubic interpolation
    p0,p1,p2,p3=x[i-1],x[i],x[i+1],x[i+2]
    return p1+.5*f*(p2-p0+f*(2*p0-5*p1+4*p2-p3+f*(3*(p1-p2)+p3-p0)))
best=[]
for ph in np.arange(1595,1604,.1):
    y=samp(ph).reshape(-1)[:1900];best.append(((np.abs(y)<4).mean()+0*ph,ph))
best.sort(reverse=True);print(best[:6]);ph=best[0][1]
b=samp(ph).reshape(-1);np.save(sys.argv[2],b)
q=np.clip(b.round(),0,255).astype('u1')
for i in range(0,2300,100):print(i,''.join(chr(c) if 32<=c<127 else '.' for c in q[i:i+100]))
v=b[2400:]-b[2400:].mean();
