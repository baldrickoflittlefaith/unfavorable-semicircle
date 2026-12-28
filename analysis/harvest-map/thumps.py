"""4: the double thump. python thumps.py WORK COPIES.npz > thumps.txt     COPIES.npz comes from harvest-notes/align.py
Loudness near 136 Hz (115-158 Hz) in 0.1 s windows. Template = mean loudness curve round the section's own thumps (copies 2 4 5), -0.8 to +0.4 s. Slid over the 1 kHz sound; score = correlation of the curves."""
import sys,numpy as np; from scipy.signal import butter,sosfiltfilt,hilbert,resample_poly,find_peaks
W=sys.argv[1]; R=1000; so=butter(3,(115,158),"band",fs=R,output="sos")
def env(x): e=np.abs(hilbert(sosfiltfilt(so,x)))**2; w=np.hanning(100); return np.sqrt(np.convolve(e,w/w.sum(),"same"))
z=np.load(sys.argv[2]); a=resample_poly(z["S"][[1,3,4]].mean(0).astype(float),10,441)*32768; e=env(a)
t=[]
for c in (9.23,14.8,20.37,25.93,31.51): i=int((c-.25)*R); t.append((i+e[i:i+500].argmax())/R)
T=np.array([e[int(round(c*R))-800:int(round(c*R))+400] for c in t]); m=T.mean(0); print("second thump of each pair in the section (s after its start):",np.round(t,3),"\nloudness curve every 0.05 s, from 0.8 s before:",(m[::50]/m.max()).round(2)); k=np.arange(5); q=np.polyfit(k,t,1); print("line: every %.4f s, scatter %.3f s"%(q[0],(t-np.polyval(q,k)).std()))
x=np.fromfile(W+"/h1.f32",np.float32).astype(float); E=np.zeros(len(x),np.float32); B=600*R
for i in range(0,len(x),B): a0=max(0,i-5000); y=env(x[a0:i+B+5000]); E[i:i+B]=y[i-a0:i-a0+min(B,len(x)-i)]
def slide(tp):
    tp=tp-tp.mean(); n=len(tp); F=1<<26; c=np.fft.irfft(np.fft.rfft(E,F)*np.conj(np.fft.rfft(tp,F)),F)[:len(E)-n+1]; cs=np.r_[0,np.cumsum(E.astype(float))]; c2=np.r_[0,np.cumsum(E.astype(float)**2)]; v=(c2[n:]-c2[:-n])-(cs[n:]-cs[:-n])**2/n; s=c/np.sqrt(np.maximum(v,1)*(tp@tp)); s[(cs[n:]-cs[:-n])/n<20]=0; return s
if __name__=="__main__": f=slide(m); b=slide(m[::-1]); np.save(W+"/thump_score.npy",f.astype(np.float32)); 
if __name__=="__main__":
  for nm,s in (("forwards",f),("backwards",b)): p,_=find_peaks(s,height=.6,distance=1000); h=np.sort(s[p])[::-1]; print(nm,"peaks over 0.6: %d, 0.7: %d, 0.8: %d, 0.9: %d; best"%tuple([(h>u).sum() for u in (.6,.7,.8,.9)]),h[:5].round(3))
  mark=np.sort(b[find_peaks(b,distance=1000)[0]])[::-1][0]; p,_=find_peaks(f,height=mark,distance=1000); print("over the best backwards score %.3f: %d places"%(mark,len(p)))
  print(" ".join("%.2f"%(i/R+.8) for i in p))
