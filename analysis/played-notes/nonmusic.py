import numpy as np,glob,subprocess,os
from synth import FS,render,score,tone
from scipy.signal import butter,sosfilt,resample_poly
def files(seed):
    L=sorted(glob.glob('/usr/lib/lib*.so.*')+glob.glob('/usr/bin/*')); L=[f for f in L if os.path.isfile(f) and not os.path.islink(f) and 4e5<os.path.getsize(f)<3e7]; return L[np.random.default_rng(seed).integers(len(L))]
def onoff(t,d,r): q=np.arange(0,d+2,.7); return np.interp(t,q,r.random(len(q)))
def made(kind,r,d):
    n=int(d*FS); t=np.arange(n)/FS
    if kind=='noise': y=r.standard_normal(n)
    elif kind=='hum':
        f=r.choice([50,60])*r.uniform(.5,3); y=sum(np.sin(2*np.pi*f*k*t+r.uniform(0,6))*r.uniform(.1,1) for k in range(1,25))+r.standard_normal(n)*.5
    elif kind=='whistle': # glides
        q=np.arange(0,d+1,.5); p=np.cumsum(np.interp(t,q,r.normal(0,1,len(q))))/FS*2; y=np.sin(2*np.pi*np.cumsum(600*2**np.clip(p,-2,2))/FS)+.2*r.standard_normal(n)
    elif kind=='buzzes': # one after the other, many harmonics, free pitch
        ev=[]; s=0
        while s<d: l=r.uniform(.2,1.5); ev.append((s,l,60*2**r.uniform(0,2.5),1)); s+=l*r.uniform(1,1.5)
        y=np.zeros(n+4*FS); h=1/np.arange(1,40)**r.uniform(0,1)
        for s,l,f,a in ev: z=tone(f,l,r,h,0,'held'); i=int(s*FS); y[i:i+len(z)]+=z
        y=y[:n]
    elif kind=='onebuzz': # one buzz with many harmonics, on and off, each harmonic by itself
        f=60*2**r.uniform(0,2); y=np.zeros(n)
        for k in range(1,33): y+=np.sin(2*np.pi*f*k*t)*(onoff(t,d,r)>.55)*k**-.3
        y+=.2*r.standard_normal(n)
    elif kind=='lines': # tones at free pitches that never change, on and off
        y=np.zeros(n)
        for f in 100*2**r.uniform(0,4.5,r.integers(5,16)): y+=np.sin(2*np.pi*f*t)*(onoff(t,d,r)>.55)
        y+=.3*r.standard_normal(n)
    elif kind in('free','10','14','9','16'): return render(score(r,d,12 if kind=='free' else int(kind),kind=='free'),r,d)
    elif kind.startswith('file'):
        b=open(files(int(r.integers(1e9))),'rb').read(); o=int(r.integers(0,max(1,len(b)//3))); b=b[o:]
        f=r.choice(['u1','<i2','<i4']); a=np.frombuffer(b[:len(b)//4*4],f).astype(float); rate=r.choice([2000,5000,8000,11025,22050]); y=resample_poly(a[:int(d*rate)],FS,rate)
    elif kind=='speech':
        w=[l.strip() for l in open('/usr/share/dict/words')] if os.path.exists('/usr/share/dict/words') else 'one the house river going under table seven water machine every little again number paper'.split()
        q=subprocess.run(['espeak-ng','-v',str(r.choice(['en-us','en-gb','de','fr','it'])),'-p',str(r.integers(20,80)),'-s',str(r.integers(110,190)),'--stdout',' '.join(r.choice(w,int(d*2.5)))],stdout=subprocess.PIPE).stdout; a=np.frombuffer(q[44:],'<i2').astype(float); y=resample_poly(a,FS,22050)[:n]
    elif kind=='text':
        s=''.join(chr(c) for c in r.choice(np.r_[32,97:123],400)); a=np.frombuffer((s*40).encode(),'u1').astype(float); rate=r.choice([500,1000,4000]); y=resample_poly(a[:int(d*rate)],FS,rate)
    return y
NON=['noise','hum','whistle','buzzes','onebuzz','lines','free','10','14','file','file2','file3','speech','text']
