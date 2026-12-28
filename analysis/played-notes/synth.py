import numpy as np
from scipy.signal import resample_poly, butter, sosfilt
FS=22050
def tone(f,d,rng,h,vib=0,env='pluck'):
    n=int(d*FS); t=np.arange(n)/FS; ph=2*np.pi*f*t+vib*np.sin(2*np.pi*5.5*t); y=sum(a*np.sin(k*ph+rng.uniform(0,6)) for k,a in enumerate(h,1) if f*k<FS*.45)
    e=np.minimum(1,t/.01)*np.minimum(1,(d-t)/.03); 
    if env=='pluck': e*=np.exp(-3*t/d)
    return y*e
def score(rng,dur,steps=12,free=False):
    """melody, chords and bass; steps: divisions of the octave; free: pitches drawn without a scale"""
    beat=rng.uniform(.25,.6); major=[0,2,4,5,7,9,11]; root=rng.integers(0,12); N=int(dur/beat); ch=[0,3,4,5,1,0,3,4]; rng.shuffle(ch); m=7; ev=[]
    def pit(deg,octv):
        s=(major[deg%7]+root)+12*(octv+deg//7)
        if steps!=12: s=round(s*steps/12)*12/steps
        if free: s+=rng.uniform(-.5,.5)
        return 440*2**((s-57)/12)
    t=0
    while t<N:
        l=rng.choice([.5,1,1,2,3]); m+=rng.integers(-2,3); m=int(np.clip(m,0,14)); ev.append((t*beat,l*beat,pit(m,4),1.)); t+=l
    for b in range(0,N,2):
        c=ch[(b//4)%8]
        for q in (0,2,4): ev.append((b*beat,2*beat*.95,pit(c+q,3),.5))
        ev.append((b*beat,beat*.9,pit(c,2),.8)); ev.append(((b+1)*beat,beat*.9,pit(c+4*(b%4==0),2),.6))
    return ev
def render(ev,rng,dur,drums=True,vib=None):
    y=np.zeros(int((dur+3)*FS)); h=1/np.arange(1,rng.integers(4,14))**rng.uniform(.7,2); env=rng.choice(['pluck','held']); v=rng.choice([0,0,.5,1.5]) if vib is None else vib; tune=2**(rng.uniform(-.5,.5)/12)
    for s,d,f,a in ev:
        z=a*tone(f*tune,d,rng,h,v,env); i=int(s*FS); z=z[:len(y)-i]; y[i:i+len(z)]+=z
    if drums:
        for s in np.arange(0,dur,rng.uniform(.25,.6)):
            n=int(.1*FS); i=int(s*FS); y[i:i+n]+=rng.uniform(.5,1.5)*rng.standard_normal(n)*np.exp(-np.arange(n)/(.02*FS))
    return y[:int(dur*FS)]
def harm(y,rng,fs=FS,speed=None,gain=None,noise=None,cut=None):
    """loss: too loud, noise, a cut of the high tones; then played slower: only the rate is changed"""
    y=y/np.std(y); 
    if gain: y=np.clip(y*gain,-1,1)
    if noise: y=y/np.std(y)+noise*rng.standard_normal(len(y))
    if cut: y=sosfilt(butter(6,cut/(fs/2),output='sos'),y)
    return y, fs/(speed or 1)
