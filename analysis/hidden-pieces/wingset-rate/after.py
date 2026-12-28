"""after.py : looks taken after the results (see the end of CHECKS.txt); described only"""
from lib import *
x=load(P/tab["one-offs/wingset"][5],SR,1); C=curves(x,SR); r=SR/16
M={k:comb(Lines(v,r),range(1,6)) for k,v in C.items()}; A=np.max(list(M.values()),0)
print("(1) lengths with M at least that of 1,853 (%.1f):"%A[0]); [print("   %.2f samples (%.4f Hz): %.1f in %s"%(LEN[i],SR/LEN[i],A[i],max(M,key=lambda k:M[k][i]))) for i in np.argsort(-A)[:12]]
l=Lines(C["100-400"],r); f=np.arange(15,40,.001); q=l.at(f); print("(2) strongest lines in the loudness of 100-400 Hz, 15 to 40 Hz (1,853 = %.4f Hz, power there %.1f, lines h 1-5: %s)"%(F0,l.at([F0])[0]," ".join("%.1f"%l.at([F0*h])[0] for h in range(1,6)))); u=[]
for i in np.argsort(-q):
    if all(abs(f[i]-f[j])>.03 for j in u): u.append(i)
    if len(u)==12: break
print("   "+"; ".join("%.3f Hz (%.2f samples) %.1f"%(f[i],SR/f[i],q[i]) for i in u))
l=Lines(x,SR); f=np.arange(10,400,.002); q=np.concatenate([l.at(f[a:a+20000]) for a in range(0,len(f),20000)]); u=[]
for i in np.argsort(-q):
    if all(abs(f[i]-f[j])>.03 for j in u): u.append(i)
    if len(u)==40: break
print("(3) sharpest lines in the wave, 10 to 400 Hz (195,000 pitches looked at; chance reaches about 11 to 14):\n   "+"; ".join("%.3f Hz %.1f"%(f[i],q[i]) for i in u)); s=np.array(sorted(f[i] for i in u)); d=s[:,None]-s; j=np.argwhere(abs(d-F0)<.02); print("   pairs f0 apart (within 0.02 Hz):",[(round(float(s[a]),3),round(float(s[b]),3)) for a,b in j] or "none","of",len(s)*(len(s)-1)//2,"pairs")
v=C["100-400"]; t=(np.arange(len(v))+.5)*16; e=sosfiltfilt(butter(3,[1000,3000],"band",fs=SR,output="sos"),x)**2; h=882; e=10*np.log10(e[:len(e)//h*h].reshape(-1,h).mean(1)+1e-12); lo=e<np.median(e)-20; lo=lo[np.minimum((t/SR*50).astype(int),len(lo)-1)]
print("(4) blocks of 16 s: swing (half height, dB) and place (part of 1,853) of the first wave of the pattern, +- chance")
for a in range(0,142,16):
    o=[]
    for m in (lo,~lo):
        k=m&(t/SR>=max(a,2))&(t/SR<min(a+16,141.5)); z=np.array([2*np.mean((v[k]-v[k].mean())*np.exp(-2j*np.pi*t[k]/p)) for p in np.r_[L0,NUL[:300]]]); o.append("%5.2f at %.2f (chance %.2f, %4.1f s)"%(4.343*abs(z[0]),np.angle(z[0])/2/np.pi%1,4.343*np.sqrt(np.mean(abs(z[1:])**2)),k.sum()/r))
    print("   %3d s  pauses %s | rest %s"%(a,*o))
