# Comparison sounds: ordinary music and speech through known steps.  NOT imitations of a UFSC video.
# python3 -I known.py WORK sources | codecs PART | lengths PART | treble PART | places
import sys,os,subprocess,itertools; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, lib
W=sys.argv[1]; what=sys.argv[2]; SR=44100; HERE=os.path.dirname(os.path.abspath(__file__)); N=('saints','joy','greensleeves','robotvoice','alsavoice')
def run(c,i=None): return subprocess.run(c,input=i,capture_output=True,check=True).stdout
def ff(x,rate_in,args,ext,tag):                     # through an encoder, back as (n,2) at the codec's own rate -> file name
    f=f'{W}/{tag}.{ext}'; run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(rate_in),'-ac','1','-i','-',*args,f],x.astype('<f4').tobytes()); return f
def mono(f,rate=SR): return lib.dec(f,rate)[:,0].copy()
def mp3(x,kbit,tag): return x if not kbit else mono(ff(x,SR,['-c:a','libmp3lame','-b:a',f'{kbit}k'],'mp3',tag+'m'))
MORE=('vorbisq4','aac72')      # added: the bit rates YouTube really used for mono sound
AFTER={'none':None,'vorbisq4':[(['-c:a','libvorbis','-q:a','4'],'webm')],'aac72':[(['-c:a','aac','-b:a','72k'],'mp4')],'vorbis':[(['-c:a','libvorbis','-b:a','104k'],'webm')],'aac128':[(['-c:a','aac','-b:a','128k'],'mp4')],'aac96':[(['-c:a','aac','-b:a','96k'],'mp4')],
 'aac64':[(['-c:a','aac','-b:a','64k'],'mp4')],'opus':[(['-ar','48000','-c:a','libopus','-b:a','128k'],'webm')],'48aac':[(['-ar','48000','-c:a','aac','-b:a','128k'],'mp4')],
 'vorbis+aac':[(['-c:a','libvorbis','-b:a','104k'],'webm'),(['-c:a','aac','-b:a','128k'],'mp4')],'aac+aac':[(['-c:a','aac','-b:a','128k'],'mp4'),(['-c:a','aac','-b:a','96k'],'mp4')]}
def after(x,name,tag):                              # -> function rate -> stereo array
    steps=AFTER[name]
    if steps is None:
        f=f'{W}/{tag}.wav'; run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_f32le',f],x.astype('<f4').tobytes())
    for i,(a,e) in enumerate(steps or []): f=ff(x if i==0 else mono(f),SR,a,e,f'{tag}{i}')
    return lambda r:lib.dec(f,r)
def src(n,g): return np.fromfile(f'{W}/{n}_{g}.f32','f4')
def show(*a): print(*a,sep='\t',flush=True)
if what=='sources':
    sys.argv=['x',W+'/s']; os.makedirs(W+'/s',exist_ok=True)
    t=open(HERE+'/../love-sound/sounds.py').read().split("src={'saints'")[0].replace('os.path.abspath(__file__)',repr(HERE+'/../love-sound/x')); exec(t,{'__name__':'x'})   # only the tunes
    P='When in the course of human events it becomes necessary for one people to dissolve the political bands which have connected them with another and to assume among the powers of the earth the separate and equal station to which the laws of nature entitle them, a decent respect to the opinions of mankind requires that they should declare the causes which impel them to the separation. '
    run(['espeak-ng','-s','150','-w',W+'/s/robotvoice.wav',P*2])
    a=np.concatenate([mono(f'/usr/share/sounds/alsa/{n}.wav') for n in ('Front_Center','Front_Left','Front_Right','Rear_Center','Rear_Left','Rear_Right','Side_Left','Side_Right')])
    for n in N:
        x=np.tile(a,3) if n=='alsavoice' else mono(f'{W}/s/{n}.wav'); x=x[:30*SR]; x=x-x.mean(); x=x/np.abs(x).max()
        for g in (0,40): (np.clip(.9*x*10**(g/20),-1,1)*.5).astype('f4').tofile(f'{W}/{n}_{g}.f32')
        show(n,len(x)/SR)
if what in('codecs','lengths','treble','lengths2','treble2'): part=int(sys.argv[3])
if what=='codecs':
    for i,(n,g,k,a) in enumerate(itertools.product(N,(0,40),(0,128,192,320),[a for a in AFTER if a not in MORE])):
        if i%3!=part: continue
        b,al=lib.test(after(mp3(src(n,g),k,f't{part}'),a,f'a{part}')); show(n,g,k,a,'%.1f'%b[0],b[1],b[2],' '.join('%.1f@%d/%d'%(o[0],o[1],o[2]//100) for o in al))
if what in('lengths','lengths2'):
    i=0
    for n,g,k,a in itertools.product(N,(0,40),(0,128,192),('vorbis','aac128','aac96','aac64','opus') if what=='lengths' else MORE):
        i+=1
        if i%3!=part: continue
        x=mp3(src(n,g),k,f't{part}')
        for L in (1,1.5,2,3,4,5,8,12,20) if what=='lengths' else (1,2,3,4,5,8,12,20,29):
            for c in ((.3,.5,.7) if L<=8 else (.5,)):      # three places in the sound, so that short pieces are not all the same notes
                s=int(max(0,min(len(x)-L*SR,c*len(x)-L*SR/2))); b,_=lib.test(after(x[s:s+int(L*SR)],a,f'a{part}'))
                if b: show(n,g,k,a,L,c,'%.1f'%b[0],b[1],b[2])
if what in('treble','treble2'):
    for i,(n,g,k,a,f) in enumerate(itertools.product(N,(0,40),(0,128),('vorbis','aac128','opus') if what=='treble' else MORE,(1000,2000,4000,6000,8000))):
        if i%3!=part: continue
        x=src(n,g); y=np.fft.rfft(x); q=np.arange(len(y))*SR/len(x); y*=1/(1+(q/f)**16)**.5; x=np.fft.irfft(y,len(x))
        get=after(mp3(x,k,f't{part}'),a,f'a{part}'); b,_=lib.test(get); show(n,g,k,a,f,'%.1f'%lib.treble(get(SR)[:,0],SR),'%.1f'%b[0],b[1],b[2])
if what=='places':
    for n in ('saints','robotvoice'):
        x=src(n,0); f=ff(x,SR,['-c:a','libmp3lame','-b:a','128k'],'mp3','p')
        def z(tag,y,r=SR): 
            b,_=lib.test(lambda q:np.repeat(np.asarray(y)[:,None],2,1) if q==r else lib.dec(tag2wav(y,r),q),rates=(r,)); show(n,tag,'%.1f'%b[0],b[1],b[2])
        z('file, trimmed (ffmpeg)',mono(f))
        y=np.frombuffer(run(['lame','--quiet','--decode','--nogap',f,'-t','-']) if 0 else run(['ffmpeg','-v','error','-flags2','+skip_manual','-i',f,'-ac','1','-f','f32le','-']),'<f4'); z('file, not trimmed (ffmpeg, all blocks)',y)
        run(['lame','--quiet','--decode',f,W+'/p.wav']); z('file, opened by LAME',mono(W+'/p.wav'))
        w=f'{W}/p_in.wav'; run(['ffmpeg','-v','error','-y','-f','f32le','-ar','44100','-ac','1','-i','-',w],x.tobytes())
        for e in ('avi','flv','mkv','mp4','mov'):
            v=f'{W}/pv.{e}'; run(['ffmpeg','-v','error','-y','-f','lavfi','-i','testsrc=s=160x120:r=30:d=30','-i',w,'-shortest','-c:v','flv1' if e=='flv' else 'mpeg4','-c:a','libmp3lame','-b:a','128k',v]); z('sound inside a video, .'+e,mono(v))
        for a in ('vorbis','aac128','opus'): 
            y=after(mono(v:=f),a,'pp'); q=48000 if a=='opus' else SR; b,_=lib.test(y); show(n,'file, trimmed, then '+a,'%.1f'%b[0],b[1],b[2])
