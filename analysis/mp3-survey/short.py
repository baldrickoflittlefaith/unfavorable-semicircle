# Added after the answers: do MP3's short blocks (192 samples, used for sharp clicks) give three places 192 apart, as in SQEN, RESQEN and FOND?
# python3 -I short.py WORK     A snare and rim-click roll played by fluidsynth, 16 and 24 hits a second: MP3 128, or none, then Vorbis q4.
import os,sys,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); W=sys.argv[1]
import numpy as np, lib
t=open(lib.H+'/../love-sound/sounds.py').read().split("saints='-")[0].replace('os.path.abspath(__file__)',repr(lib.H+'/../love-sound/x')); q={'__name__':'x'}; a=sys.argv; sys.argv=['x',W+'/s']; exec(t,q)
for rate in(16,24):
    q['midi'](W+'/h.mid',120,[(i*2/rate,1/rate,9,(38,37,42)[i%3],110) for i in range(20*rate)],{}); subprocess.run(['fluidsynth','-ni','-q','-g','0.6','-r','44100','-F',W+'/h.wav',q['SF'],W+'/h.mid'],capture_output=True)
    for m in(0,1):
        f=W+'/h.wav'
        if m: subprocess.run(['lame','--quiet','-m','m','-b','128',f,W+'/h.mp3']); f=W+'/h.mp3'
        subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ac','1','-c:a','libvorbis','-q:a','4',W+'/h.webm'])
        z,k,u=lib.grid(lib.dec(W+'/h.webm',44100)[:,0]); far=np.abs((np.arange(576)-k+288)%576-288)>3; print('%d hits a second'%rate,'MP3, then Vorbis' if m else 'Vorbis only',' '.join('%.1f@%d'%((u[i]-u[far].mean())/u[far].std(),i) for i in np.argsort(-u)[:5]),sep='\t')
