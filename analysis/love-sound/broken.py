# What does a broken MP3 of a very loud song look like?  A comparison of processes, NOT an imitation of a UFSC video.
# usage: python3 -I broken.py WORK      after sounds.py
#  gapNN   the clipped song straight to MP3, NN = gain
#  float   the same gain with NO clipping before the MP3 program (numbers far past full scale), clipped on decoding
#  bytes   the clipped song's MP3 with some of its bytes changed at random
# Reports: silent gaps longer than 200 samples (start and end, counted from the MP3 block grid) and bursts:
#  share of 576-sample blocks where less than half the samples lie near one of the two main levels
import sys,subprocess,numpy as np
SR=44100; W=sys.argv[1]
def run(c,i=None): return subprocess.run(c,input=i,capture_output=True)
def dec(f): return np.clip(np.frombuffer(run(['ffmpeg','-v','quiet','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-']).stdout,'f4'),-1,1).copy()
def report(name,x,place):
    q=np.abs(x)<2e-3; e=np.flatnonzero(np.diff(np.r_[0,q.astype(int),0])); g=[(a,b) for a,b in zip(e[::2],e[1::2]) if b-a>=200 and a>2000 and b<len(x)-6000]
    y=x[~q]; h,ed=np.histogram(y,100,(-1.2,1.2)); c=(ed[1:]+ed[:-1])/2; m=np.median(y); p=[]
    k=int(h.argmax()); p.append(c[k]); h2=h.copy(); h2[max(0,k-6):k+7]=0; p.append(c[int(h2.argmax())])
    n=len(x)//576; z=x[:n*576].reshape(-1,576); near=((np.abs(z-p[0])<.09)|(np.abs(z-p[1])<.09)).mean(1); sil=(np.abs(z)<2e-3).mean(1)>.5
    print(name,'length %.1f s'%(len(x)/SR),'levels %.2f %.2f'%tuple(p),'burst blocks %.3f'%(near[~sil]<.5).mean(),'gaps',len(g),sep='\t')
    for a,b in g[:12]: print('      gap at %.2f s, %d samples = %.2f blocks; from the grid: start %d, end %d'%(a/SR,b-a,(b-a)/576,(a-place)%576,(b-place)%576))
report('LOVE',np.fromfile(W+'/LOVE.f32','f4'),1)
for n in ('saints','joy'):
    x=np.fromfile(f'{W}/{n}_0_clip.f32','f4')*2
    for g in (40,60,80): report(f'{n}_gain{g}',np.fromfile(f'{W}/{n}_{g}_mp3.f32','f4'),48)
    for g in (20,40,60,80,100,120):
        r=run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','128k',W+'/f.mp3'],(x*10**(g/20)).astype('f4').tobytes())
        if r.returncode: print(n,'float',g,'the program refused:',r.stderr[-120:].decode()); continue
        z=dec(W+'/f.mp3'); z.tofile(f'{W}/{n}_{g}_float.f32'); report(f'{n}_float{g}',z,48)
    y=(np.fromfile(f'{W}/{n}_60_clip.f32','f4')*32767).astype('<i2').tobytes()
    run(['lame','--quiet','-r','-s','44.1','-m','m','--bitwidth','16','-b','128','-',W+'/b.mp3'],y); m=np.frombuffer(open(W+'/b.mp3','rb').read(),'u1')
    for per in (20000,5000,1500,500):
        g=np.random.default_rng(per); c=m.copy(); i=g.choice(np.arange(3000,len(c)),len(c)//per,False); c[i]=g.integers(0,256,len(i)); open(W+'/c.mp3','wb').write(c.tobytes())
        z=dec(W+'/c.mp3'); z.tofile(f'{W}/{n}_{per}_bytes.f32'); report(f'{n}_bytes_1_in_{per}',z,48)
