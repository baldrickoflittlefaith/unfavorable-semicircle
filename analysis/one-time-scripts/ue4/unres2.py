# exact undo of the 5000 Hz stereo -> 44100 Hz resampling: band-limited resample at calibrated phase. unres2.py noise.pkl out.npy
import sys,pickle,numpy as np
d=pickle.load(open(sys.argv[1],'rb'));a=[v for m,v in d.items() if m.startswith('0ab8597b')][0]['a'].astype('f8')[:42000]
x=a*128
O=pickle.load(open('dec_0ab.pkl','rb')) if len(sys.argv)<4 else []
X=np.fft.rfft(x,axis=0);f=np.fft.rfftfreq(len(x),1/44100)
W=np.where(f<2500,1,0.)  # original band
xb=np.fft.irfft(X*W[:,None],len(x),axis=0)
def samp(ph,r=8.82,K=24):
    t=np.arange(ph,38600,r);i=np.floor(t).astype(int);y=0
    for j in range(-K,K+1):
        u=t-(i+j);w=np.sinc(u)*np.cos(np.pi*u/(2*K+2))**2;y=y+w[:,None]*xb[i+j]
    return y
for ph in(1601.1,1605.9):pass
best=[]
b0=np.zeros(2250);ok=np.zeros(2250,bool)
for p,L,w in O:
    b0[p]=L+1
    if w and w[2]<9:b0[p+4:p+4+L]=list(w[0].encode());ok[p:p+5+L]=1
for ph in np.arange(1595,1612,.2):
    y=samp(ph).reshape(-1)+128
    for s in(0,2,-2):
        z=np.roll(y,-s)[:2250];best.append((np.sqrt(((z-b0)[ok]**2).mean()),round(ph,2),s))
best.sort();print(best[:5]);_,ph,s=best[0]
y=samp(ph).reshape(-1)+128
if s>0:y=y[s:]
g=np.polyfit(y[:2250][ok],b0[ok],1);print('gain/offset',g);y=y*g[0]+g[1]
r=(y[:2250]-b0)[ok];print('error sd %.2f  exact %.2f  within2 %.2f'%(r.std(),(abs(r)<.5).mean(),(abs(r)<2.5).mean()))
np.save(sys.argv[2],y)
q=np.clip(y.round(),0,255).astype('u1')
for i in range(0,2400,100):print(i,''.join(chr(c) if 32<=c<127 else '.' for c in q[i:i+100]))
