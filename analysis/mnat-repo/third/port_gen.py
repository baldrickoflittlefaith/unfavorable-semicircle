"""M, N of CHECKS.txt. Use: python3 -I port_gen.py PROJECT"""
import sys,resource,numpy as np; sys.argv=[sys.argv[0],sys.argv[1],"",""]; exec(open(__file__.replace("port_gen","sounds")).read().split('if "B" in do')[0]); S=44100
x=load(A+"♐PORT.mp4",sr=11025).mean(1).astype(float); s=11025; e=x[-int(13.4*s):]; n=1<<22
def seek(q,y):
    m=len(q); q=q-q.mean(); n=1<<int(np.ceil(np.log2(len(y)+m))); c=np.fft.irfft(np.fft.rfft(y,n)*np.conj(np.fft.rfft(q,n)),n)[:len(y)-m]; k=np.cumsum(np.r_[0,y*y]); v=c/np.sqrt((q@q)*(k[m:len(y)]-k[:len(y)-m])+1e-9); i=int(np.abs(v).argmax()); return round(float(v[i]),2),round(i/s,2)
body=x[:-int(13.6*s)]
print("M. PORT's last 13.4 s, pieces of 3 s in the rest: forwards",[seek(e[int(t*s):int((t+3)*s)],body) for t in (0,3,6,9)],"backwards",[seek(e[int(t*s):int((t+3)*s)][::-1],body) for t in (0,3,6,9)])
z=load(A+"♐PORT.mp4",sr=2756).mean(1).astype(float); q0=z[-int(9*2756):-int(7.5*2756)]; one=z[:int(715.4*2756)]; n=1<<21; F=np.fft.rfft(one,n); K=np.cumsum(np.r_[0,one*one]); r=[]
def fast(q): m=len(q); q=q-q.mean(); c=np.fft.irfft(F*np.conj(np.fft.rfft(q,n)),n)[:len(one)-m]; v=np.abs(c)/np.sqrt((q@q)*(K[m:len(one)]-K[:len(one)-m])+1e-9); i=int(v.argmax()); return round(float(v[i]),3),round(i/2756,2)
for v in np.exp(np.linspace(0,np.log(2),1400)):                                     # 1.5 s of the end, slowed v times, in the passage; v = how much faster the end plays. The same backwards for comparison
    q=np.interp(np.arange(0,len(q0)-1,1/v),np.arange(len(q0)),q0); r.append((*fast(q),round(float(v),4),*fast(q[::-1])))
print("   1.5 s of the end at 1 to 2 times the speed, best three (likeness, second, speed):",[t[:3] for t in sorted(r)[::-1][:3]],"| backwards, best",max(t[3] for t in r),flush=True)
def sp(a,b): z=x[int(a*s):int(b*s)]; z=z[:len(z)//4096*4096].reshape(-1,4096)*np.hanning(4096); q=(np.abs(np.fft.rfft(z))**2).mean(0); f=np.arange(len(q))*s/4096; o=q[4:].argsort()[::-1][:6]+4; return "level %.1f dB, middle of the power %.0f Hz, strongest %s"%(10*np.log10((x[int(a*s):int(b*s)]**2).mean()),f[(np.cumsum(q)/q.sum()).searchsorted(.5)],sorted({int(round(f[i])) for i in o}))
for a,b in ((4380,4404),(4405,4418)): print(f"   {a} to {b} s:",sp(a,b))
g=load(A+"♐GEN.mp4",2170,118).mean(1).astype(float); N=1<<16; w=4410; L=[]
for i in range(0,len(g)-w,w):
    q=np.abs(np.fft.rfft(g[i:i+w]*np.hanning(w),N)); u=slice(int(30*N/S),int(2000*N/S)); k=u.start+q[u].argmax(); L.append((2170+i/S,k*S/N,20*np.log10(np.sqrt((g[i:i+w]**2).mean())+1e-9)))
L=np.array(L); print("N. GEN, strongest tone from 30 to 2,000 Hz and level (dB), one value a second:"); print("  "," ".join("%d:%.0f(%.0f)"%tuple(v) for v in L[::10]))
st=np.abs(np.diff(12*np.log2(L[:,1]))); t=L[1:,0]
for a,b in ((2170,2190),(2196,2286)): k=(t>a)&(t<b); print(f"   {a} to {b} s: from one 0.1 s to the next the tone moves {np.median(st[k]):.2f} semitones (middle), under 1 semitone in {(st[k]<1).mean():.2f}; range {np.percentile(L[1:,1][k],[5,50,95]).round(0)} Hz")
