"""overlap.py WORK : how FORM 0 and FORM 1 share a recording, whether FORM 2 joins on, and whether the cut came before the stretching."""
import sys; import numpy as np; from scipy.fft import rfft,irfft,next_fast_len; from scipy.signal import butter,sosfiltfilt
W=sys.argv[1]; SR=44100; S=5160; a,b,c=[np.load(f'{W}/form{i}.npy')[0].astype(float) for i in range(3)]; z=[np.load(f'{W}/path_form{i}.npz') for i in range(3)]
def slide(q,h):
    q=np.asarray(q,float); h=np.asarray(h,float)
    N=next_fast_len(len(h)+len(q)); r=irfft(np.conj(rfft(q,N))*rfft(h,N),N)[:len(h)-len(q)+1]; e=np.r_[0,np.cumsum(h*h)]; r=r/np.sqrt((e[len(q):]-e[:-len(q)])*(q@q)+1e-9); i=int(r.argmax()); return r[i],i
sh=[]
for t in range(5,680,15): q=b[t*SR:(t+3)*SR]; lo=int((t+208)*SR); v,i=slide(q,a[lo:lo+8*SR]); sh.append((t,v,lo+i-t*SR))
sh=np.array(sh); m=int(np.median(sh[:,2])); print('FORM 1 starts %d samples (%.4f s) into FORM 0; 3 s pieces: %d of %d agree within 3 samples; shifts %d to %d; score middle %.3f, lowest %.3f'%(m,m/SR,(abs(sh[:,2]-m)<=3).sum(),len(sh),sh[:,2].min(),sh[:,2].max(),np.median(sh[:,1]),sh[:,1].min()))
n=min(len(b),len(a)-m)//SR; x,y=a[m:m+n*SR].reshape(n,SR),b[:n*SR].reshape(n,SR); r=(x*y).sum(1)/np.sqrt((x*x).sum(1)*(y*y).sum(1)); print('whole shared stretch, %d blocks of 1 s: middle %.3f, 0.8 or more %.3f, 0.6 or more %.3f, lowest %.3f at %d s of FORM 1'%(n,np.median(r),(r>=.8).mean(),(r>=.6).mean(),r.min(),r.argmin())); print('one recording so far: %.2f s = %.2f min'%((m+len(b))/SR,(m+len(b))/SR/60))
va,vb=[np.load(f'{W}/raw_form{i}.npz')['x'] for i in (0,1)]; D=float(z[0]['D']); lag=int(round(m/D*S)); out=[]
for t in range(60,2850,60): q=vb[t*SR:(t+5)*SR]; lo=t*SR+lag-6000; v,i=slide(q,va[lo:lo+5*SR+12000]); out.append((v,lo+i-t*SR-lag))
out=np.array(out); one=np.median(out[:,1]); fix=[]
for t in range(60,2850,60): q=vb[t*SR:(t+5)*SR]; w=va[t*SR+lag+int(one):][:5*SR]; fix.append((q@w)/np.sqrt((q@q)*(w@w)))
fix=np.array(fix); print('the videos themselves, 5 s blocks, %d places: at one fixed shift middle %.3f, 0.8 or more %.2f, under 0.5 %.2f; best shift near by: middle score %.3f, shifts from %d to %d samples'%(len(fix),np.median(fix),(fix>=.8).mean(),(fix<.5).mean(),np.median(out[:,0]),out[:,1].min(),out[:,1].max()))
del va,vb; g=(int(z[1]['p'])+lag-int(z[0]['p']))%S; print('the joins of the two videos are',min(g,S-g),'samples apart (0 if cut after stretching, given the shift is right to about 1,100)')
# does FORM 2 join on to FORM 1, or FORM 1 to FORM 0, in the stretched sound?
for i in (0,1): 
    e=[np.load(f'{W}/raw_form{j}.npz')['x'] for j in (i,i+1)]; q=e[1][int(z[i+1]['p']):][:S]; en=e[0]; k=np.flatnonzero(np.abs(en)>.05)[-1]; q2=en[k-S:k]; print('FORM',i,'last sound at %.3f s of %.3f'%(k/SR,len(en)/SR),'| its last piece in the first 0.5 s of FORM',i+1,'%.3f'%slide(q2,e[1][:SR//2])[0],'reversed %.3f'%slide(q2[::-1],e[1][:SR//2])[0])
from scipy.signal import resample_poly
A,B,C=[resample_poly(x.astype('f4'),40,441) for x in (a,b,c)]; M=m*40/441; k0=int(round(M)); n=min(len(B),len(A)-k0)//4000; x,y=A[k0:k0+n*4000].reshape(n,-1),B[:n*4000].reshape(n,-1); r=(x*y).sum(1)/np.sqrt((x*x).sum(1)*(y*y).sum(1)); print('the same blocks under 2,000 Hz: middle %.3f, 0.8 or more %.3f, 0.6 or more %.3f; lowest five'%(np.median(r),(r>=.8).mean(),(r>=.6).mean()),[(int(q),round(float(r[q]),2)) for q in np.argsort(r)[:5]])
# the videos in pieces of 0.08 s: the same wave, but shifted differently from piece to piece?
va,vb=[np.load(f'{W}/raw_form{i}.npz')['x'] for i in (0,1)]; o=[]; rng=np.random.default_rng(1)
for k in np.linspace(500,24000,120).astype(int): t=int(z[1]['p'])+k*S+700; q=vb[t:t+3528]; v,i=slide(q,va[t+lag-9000:t+lag+9000]); v2=slide(q[::-1],va[t+lag-9000:t+lag+9000])[0]; o.append((v,i-9000,v2))
o=np.array(o); del va,vb; g=o[:,0]>.8; print('0.08 s pieces of the FORM 1 video near the same moment of the FORM 0 video: 0.8 or more %.2f (reversed %.2f); their shifts spread from %d to %d samples, middle half %d to %d'%(g.mean(),(o[:,2]>.8).mean(),o[g,1].min(),o[g,1].max(),*np.percentile(o[g,1],[25,75])))
# FORM 2 in the two others, 1 s pieces under 2,000 Hz ; luck: reversed. Quiet places of the target left out
F=4000; h=np.r_[A[:k0],B]; N=next_fast_len(len(h)+F); FH=rfft(h,N); ce=np.r_[0,np.cumsum(h.astype(float)**2)]; en=np.sqrt(ce[F:]-ce[:-F]); R=[]
for t in range(0,896,2):
    for d in (1,-1): q=C[t*F:(t+1)*F][::d]; r=irfft(np.conj(rfft(q,N))*FH,N)[:len(h)-F+1]/(en*np.sqrt(q@q)+1e-6); r[en<.1*np.median(en)]=0; k=int(r.argmax()); R.append((float(r[k]),t,k/F,d))
for d in (1,-1): f=sorted([r for r in R if r[3]==d],reverse=True); print('FORM 2 in FORM 0+1, 1 s pieces,','forwards' if d==1 else 'reversed',': middle %.3f, best'%np.median([r[0] for r in f]),[('%.3f'%v,t,'%.2f'%k) for v,t,k,_ in f[:10]])
