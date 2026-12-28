"""Ordinary sounds stretched by known programs. Comparison only: nothing here imitates or goes into a UFSC file.
make.py WORK sources | train | test       numpy; ffmpeg, soundstretch, rubberband, fluidsynth, espeak-ng"""
import numpy as np, subprocess, sys, os
SR=44100; HERE=os.path.dirname(os.path.abspath(__file__))
def run(c,i=None): return subprocess.run(c,input=i,capture_output=True,check=True).stdout
def dec(f,*a): return np.frombuffer(run(['ffmpeg','-nostdin','-v','error','-threads','1',*a,'-i',f,'-vn','-ac','1','-ar',str(SR),'-f','f32le','-']),'<f4').copy()
def wav(x,f): run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',f],np.asarray(x,'<f4').tobytes()); return f
def ff(x,*af): return np.frombuffer(run(['ffmpeg','-v','error','-threads','1','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',','.join(af),'-ar',str(SR),'-f','f32le','-'],np.asarray(x,'<f4').tobytes()),'<f4').copy()
def paul(x,s,half,rng):
    """Paulstretch as in Audacity 2.1.3's Paulstretch.cpp. half = block step out; the window is twice that."""
    N=2*half; win=.5-.5*np.cos(2*np.pi*np.arange(N)/N); a=.5+.5*np.cos(np.pi*np.arange(half)/half); h=(1+.5**.5)*.5; amp=h-(1-h)*np.cos(2*np.pi*np.arange(half)/half)
    s=1+(s-1)*len(x)/(len(x)-N); old=np.zeros(N); out=[]; p=0.
    while int(p)+N<=len(x):
        M=np.abs(np.fft.rfft(x[int(p):int(p)+N]*win)); M[0]=0; y=np.fft.irfft(M*np.exp(2j*np.pi*rng.random(len(M))),N); out.append((y[:half]*(1-a)+old[half:]*a)*amp*2); old=y; p+=half/s
    return np.concatenate(out).astype('f4')
def soundtouch(x,s,seq=0,seek=0,ovl=8.):
    """SoundTouch's cut-and-overlap from its published TDStretch.cpp; the 125/25 ms are those of the version inside Audacity 2.1.3 (at half speed and slower)."""
    t=max(.5,1/s); seq=seq or int(125.5-50*(t-.5)); seek=seek or int(25.5-10/1.5*(t-.5))
    n=int(SR*ovl/1000)//8*8; W=int(SR*seq/1000); K=int(SR*seek/1000); skip=(W-n)/s; f=np.arange(n)/n; i=np.arange(K); hr=1-.25*((2*i-K)/K)**2; mid=np.zeros(n); q=0.; out=[]; x=np.asarray(x,float); c2=np.concatenate([[0],np.cumsum(x*x)])
    while int(q)+W+K<=len(x):
        r=x[int(q):]; c=np.correlate(r[:K+n-1],mid,'valid')/np.sqrt(np.maximum(c2[int(q)+n:int(q)+n+K]-c2[int(q):int(q)+K],1e-9)); c=(c+.1)*hr; o=int(np.argmax(c)) if c.max()>0 else 0
        b=r[o:o+W]; out+=[b[:n]*f+mid*(1-f),b[n:W-n]]; mid=b[W-n:W]; q+=skip
    return np.concatenate(out).astype('f4')
def soundstretch(x,s,W): wav(x,W+'/ss.wav'); run(['soundstretch',W+'/ss.wav',W+'/so.wav','-tempo=%.4f'%(100/s-100)]); return dec(W+'/so.wav')
def rubber(x,s,W,fine): wav(x,W+'/r.wav'); run(['rubberband','-q',*(['-3'] if fine else ['-2']),'-t',str(s),W+'/r.wav',W+'/ro.wav']); return dec(W+'/ro.wav')
def atempo(x,s):
    a=[]; 
    while s>2: a.append('atempo=0.5'); s/=2
    return ff(x,*a,'atempo=%.6f'%(1/s))
def plain(x,s,how):
    if how=='fine': return ff(x,'asetrate=%d'%round(SR/s),'aresample=%d:filter_size=64:cutoff=0.95'%SR)
    t=np.arange(int((len(x)-1)*s))/s; k=t.astype(int); return (x[k] if how=='stairs' else x[k]*(1-(t-k))+x[k+1]*(t-k)).astype('f4')
def codec(x,c,W):
    f=W+('/c.mp4' if c=='aac' else '/c.webm'); run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',*(['-c:a','aac','-b:a','128k'] if c=='aac' else ['-c:a','libvorbis','-b:a','104k']),f],np.asarray(x,'<f4').tobytes()); return dec(f)
KIND={'none':'-','fine':'P','line':'P','stairs':'P','soundstretch':'C','audacity':'C','atempo':'C','rubber2':'V','rubber3':'V','paul':'R'}
def stretch(x,how,s,W,rng,half=4096):
    if how=='none': return x
    if how in('fine','line','stairs'): return plain(x,s,how)
    if how=='soundstretch': return soundstretch(x,s,W)
    if how=='audacity': return soundtouch(x,s)
    if how=='atempo': return atempo(x,s)
    if how=='paul': return paul(x,s,half,rng)
    return rubber(x,s,W,how=='rubber3')
def sources(W):
    os.makedirs(W+'/s',exist_ok=True); t=open(HERE+'/../love-sound/sounds.py').read().split("src={'saints'")[0]; a=sys.argv; sys.argv=['x',W+'/s']; exec(t,{'__name__':'x','__file__':HERE+'/../love-sound/x'}); sys.argv=a
    run(['espeak-ng','-s','150','-w',W+'/s/robotvoice.wav','When in the course of human events it becomes necessary for one people to dissolve the political bands which have connected them with another and to assume among the powers of the earth the separate and equal station to which the laws of nature entitle them, a decent respect to the opinions of mankind requires that they should declare the causes which impel them to the separation. '*2])
    for n in ('saints','joy','greensleeves','robotvoice'): save(W,n,dec(f'{W}/s/{n}.wav'))
    save(W,'alsavoice',np.tile(np.concatenate([dec(f'/usr/share/sounds/alsa/{n}.wav') for n in ('Front_Center','Front_Left','Front_Right','Rear_Center','Rear_Left','Rear_Right','Side_Left','Side_Right')]),3)); save(W,'fdr',dec(os.path.expanduser('~/speech-samples/fdr.wav'),'-ss','20','-t','40'))
def save(W,n,x): x=x[:40*SR]; x=x-x.mean(); np.save(f'{W}/{n}.npy',(.5*x/np.abs(x).max()).astype('f4'))
def plan(which):
    """name, source, method, slowing, half block, codec"""
    rng=np.random.default_rng(1 if which=='train' else 2); S=('saints','joy','robotvoice') if which=='train' else ('greensleeves','alsavoice','fdr'); out=[]
    for how in KIND:
        for i in range(6 if which=='train' else 10):
            if how=='none': s=1.
            else: s=float(np.round(np.exp(rng.uniform(np.log(1.5),np.log(20))),2))
            out.append((f'{which}_{how}_{i}',S[i%3],how,s,int(rng.choice([1024,2048,4096,8192])),('aac','vorbis')[i//3%2]))
    return out
def build(p,W,secs=60):
    n,src,how,s,half,c=p; rng=np.random.default_rng(abs(hash(n))%1 + sum(map(ord,n))); x=np.load(f'{W}/{src}.npy'); L=int(min(len(x),(secs*SR)/s+6*SR)); a=(len(x)-L)//2; return codec(stretch(x[a:a+L],how,s,W,rng,half)[:secs*SR],c,W)
if __name__=='__main__':
    W=sys.argv[1]
    if sys.argv[2]=='sources': sources(W)
    else:
        for p in plan(sys.argv[2]): y=build(p,W); np.save(f'{W}/{p[0]}.npy',y); print(*p,'%.1f'%(len(y)/SR),sep='\t',flush=True)
