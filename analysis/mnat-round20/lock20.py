"""lock20.py REPO : is Unity 4.6.5f1's player in LOCK's left side? One block sought in the whole program, all others predicted. Marks 5 in CHECKS.txt. The programs are read as bytes, never run; nothing of them is printed."""
import sys,subprocess,numpy as np
from scipy.signal import butter,sosfiltfilt
P=sys.argv[1]; r=3000; f0,f1=372,1643; BL=4096; q=butter(4,(200,740),btype='band',fs=r,output='sos')
x=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(f0),'-t',str(f1-f0),'-i',P+'/one-offs/first-channel/♐LOCK-P5VLrA8M-Y8.mkv','-map','0:a:0','-ac','2','-ar',str(r),'-f','f32le','-'],capture_output=True,stdin=subprocess.DEVNULL).stdout,'<f4').reshape(-1,2).astype(float); S=[sosfiltfilt(q,x[:,c]) for c in(0,1)]
def wave(b,back=True,rate=1500.):
    b=b.astype(float)-128; b=b[::-1] if back else b; n=int(len(b)*r/rate); return sosfiltfilt(q,b[np.minimum((np.arange(n)*rate/r).astype(int),len(b)-1)])
def corr(a,b): return (a@b)/np.sqrt((a@a)*(b@b)+1e-12)
def seek(w,s,i,n):
    t=s[i:i+n]; m=2**int(np.ceil(np.log2(len(w)+n))); c=np.fft.irfft(np.fft.rfft(w,m)*np.conj(np.fft.rfft(t,m)),m)[:len(w)-n]; cs=np.r_[0,np.cumsum(w*w)]; c/=np.sqrt((cs[n:n+len(c)]-cs[:len(c)])*(t@t))+1e-9; k=int(np.abs(c).argmax()); z=np.abs(c).max()/c.std(); return k,c[k],z
def run(name,b,s,back=True,rate=1500.,at=None,off=0):
    w=wave(b,back,rate); n=int(BL*r/1500); mid=len(s)//2//n*n
    if at is None:
        k,c,z=seek(w,s,mid,60*r); d=k-mid; note='60 s from the middle sought in all of it: %+.3f, %.1f times the usual'%(c,z)
    else: d=at; note='place given'
    d+=off; v=[]; lk=[]; rng=np.random.default_rng(0)
    for i in range(0,len(s)-n,n):
        if 0<=i+d and i+d+n<=len(w): v.append(corr(s[i:i+n],w[i+d:i+d+n])); lk+= [corr(s[i:i+n],w[j:j+n]) for j in rng.integers(0,len(w)-n,30)]
    v=np.array(v); line=np.quantile(np.abs(lk),.999) if lk else 9; print('%-36s %s | blocks over luck (%.3f): %d of %d, middle %+.3f'%(name,note,line,(np.abs(v)>line).sum(),len(v),np.median(v) if len(v) else 0),flush=True); return d
U=np.fromfile(P+'/sources/reference-files/unity/unpacked/player_win.exe',np.uint8); C=np.fromfile(P+'/sources/reference-files/cnc3/unpacked/CNC3.exe',np.uint8); L=S[0]
d=run("Unity's player, backwards",U,L); print('   byte at 372 s: %d, so at 0:00 byte %d'%(len(U)-1-d/2,len(U)-1-d/2+372*1500))
run('the same, right side of LOCK',U,S[1],at=d); run('one byte early',U,L,at=d,off=-2); run('one byte late',U,L,at=d,off=2); run('four bytes late',U,L,at=d,off=8)
run('forwards',U,L,back=False); run('0.1% too fast',U,L,rate=1501.5); run('CNC3.exe, backwards',C,L)
