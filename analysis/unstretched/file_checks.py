"""file_checks.py WORK : step 4 and 5 of CHECKS.txt: tones as whole numbers of samples, offset, printable characters, clipping before or after, hum, flatness and band edge."""
import sys,os; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from scipy.fft import rfft; W=sys.argv[1]; SR=44100; X={n:np.load(f'{W}/{n}.npy').astype('f8') for n in ('neo','form0','form1','form2')}
def tone(x,near,width=4):
    n=len(x); N=1<<22; P=np.abs(rfft(x*np.hanning(n),N)); a,b=int((near-width)*N/SR),int((near+width)*N/SR); i=a+int(P[a:b].argmax()); p,q,r=np.log(P[i-1:i+2]); f=(i+.5*(p-r)/(p-2*q+r))*SR/N; bg=np.median(P[int(max(near-60,5)*N/SR):int((near+60)*N/SR)]); return f,20*np.log10(P[i]/bg)
print('(a) tones, 2 to 10 s each')
for n,t,d,w in (('form0',105,10,56),('form0',175,10,56),('form1',786,5,48),('form1',809,8,48),('form1',866,8,52),('form2',10.5,6,48),('form2',10.5,6,16),('form2',72,3,16),('form2',104,8,128),('form2',104,8,8),('form2',117,5,16),('form2',156,3,16),('form2',463,8,8),('form2',650,10,16),('form2',780,10,16),('form2',860,10,16)):
    f,h=tone(X[n][0][int(t*SR):int((t+d)*SR)],SR/w); print('  %s %.0f s: %.3f Hz = 44,100/%.4f, %.0f dB over its surroundings'%(n,t,f,SR/f,h))
print('(d) NEO hum'); 
for a,b in ((0,1.1),(4.7,6.2),(27.75,28.4)): print('  %.1f-%.1f s:'%(a,b),', '.join('%.2f Hz (%.0f dB) = %.3f x %d'%(*tone(X['neo'][0][int(a*SR):int(b*SR)],k*50.05,6),tone(X['neo'][0][int(a*SR):int(b*SR)],k*50.05,6)[0]/k,k) for k in (1,3,5,7,9,11,13,15,2,4,6)))
def alaw(b): b=b^0x55; e=(b>>4)&7; m=(b&15)*16+8; v=np.where(e>0,(m+256)<<np.maximum(e-1,0),m); return np.where(b&128,v,-v)/32768
def ulaw(b): b=~b&255; e=(b>>4)&7; v=(((b&15)*8+132)<<e)-132; return np.where(b&128,-v,v)/32768
def nearest(x,t): v=t(np.arange(256)); o=np.argsort(v); return o[np.clip(np.searchsorted((v[o][1:]+v[o][:-1])/2,x),0,255)]
def run(m): d=np.diff(np.r_[0,m.astype(int),0]); a,b=np.flatnonzero(d==1),np.flatnonzero(d==-1); return int((b-a).max()) if len(a) else 0
print('(b) printable share, longest run, longest run when shuffled; offset; flatness of the spectrum 200-14,000 Hz; share of energy under 1,000 Hz; samples within 15% of the usual top level')
rng=np.random.default_rng(1)
for n,v in X.items():
    x=v[0]; o=[]
    for lab,f in (('unsigned',lambda x:np.clip(np.round(x*128+128),0,255).astype(int)),('signed',lambda x:np.clip(np.round(x*128),-128,127).astype(int)&255),('mu-law',lambda x:nearest(x,ulaw)),('A-law',lambda x:nearest(x,alaw)),('16-bit bytes',lambda x:np.clip(x*32768,-32768,32767).astype('<i2').view('u1').astype(int))):
        b=f(x); m=((b>=32)&(b<127))|(b==10)|(b==13); o.append('%s %.2f, %d, %d'%(lab,m.mean(),run(m),run(rng.permutation(m))))
    P=np.mean([np.abs(rfft(x[i:i+8192]*np.hanning(8192)))**2 for i in np.linspace(0,len(x)-8192,3000).astype(int)],0); fr=np.arange(len(P))*SR/8192; q=P[(fr>200)&(fr<14000)]; c=np.cumsum(P)/P.sum(); a=np.abs(x); L=np.median(a); up=10*np.log10(P/P.max()+1e-14); edge=fr[np.flatnonzero(np.convolve(up,np.ones(5)/5,'same')>-75)[-1]]
    print(' ',n,'|',' | '.join(o),'| offset %.5f'%x.mean(),'| flatness %.3f'%(np.exp(np.log(q).mean())/q.mean()),'| under 1 kHz %.2f'%c[np.searchsorted(fr,1000)],'| near the level %.2f'%((a>.85*L)&(a<1.15*L)).mean(),'| last sound at %.0f Hz'%edge,flush=True)
del X; from build import lay,S,OV
print('(c) share of samples under half the usual level, inside joins and outside')
def inside(y,p): K=min((len(y)-p)//S-1,8000); a=np.abs(y[p+S:p+S+K*S].reshape(K,S)); lo=(a<.5*np.median(a)).mean(0); return 'inside %.4f, outside %.4f, ratio %.3f'%(lo[76:276].mean(),lo[600:5000].mean(),lo[76:276].mean()/lo[600:5000].mean())
from make import codec
for n,q in (('neo','neo-left'),('form0','form0'),('form1','form1'),('form2','form2')):
    z=np.load(f'{W}/path_{n}.npz'); p=int(z['p']); pos=z['pos']-z['pos'].min(); pos=pos[:3800]; r=np.load(f'{W}/{n}.npy')[0,:pos.max()+2*S].astype(float); x=np.load(f'{W}/raw_{q}.npz')['x'][:3800*S].astype(float); L=np.median(np.abs(r)); cl=lambda v:np.clip(v*20,-L,L); so=lay(cl(r),p,pos,len(x)); af=cl(lay(r,p,pos,len(x)))
    print(' ',n,'the video:',inside(x,p),'| clipped first:',inside(codec(so,'aac',W)[1024*0:].astype(float),p),'| clipped after:',inside(codec(af,'aac',W).astype(float),p),flush=True)
