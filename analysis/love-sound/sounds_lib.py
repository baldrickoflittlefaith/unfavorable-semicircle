# clip -> MP3 128k mono -> Vorbis 104k, as in sounds.py
import subprocess,numpy as np
def run(c,i=None): return subprocess.run(c,input=i,capture_output=True,check=True).stdout
def dec(f): return np.frombuffer(run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','44100','-f','f32le','-']),'f4').copy()
def chain(y,W):
    run(['lame','--quiet','-r','-s','44.1','-m','m','--bitwidth','16','-b','128','-',W+'/g.mp3'],(np.clip(y,-1,1)*32767).astype('<i2').tobytes())
    run(['ffmpeg','-v','error','-y','-i',W+'/g.mp3','-c:a','libvorbis','-b:a','104k',W+'/g.ogg']); return dec(W+'/g.ogg')
