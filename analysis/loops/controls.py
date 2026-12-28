"""Sounds made by us: a loop of noise (7.3 s, 20 turns), a chord with a beat every 0.5 s under fresh noise, plain noise; saved as Vorbis at 44.1 kHz.  LOOPS=workfolder python -B controls.py"""
import os,subprocess,numpy as np; W=os.environ["LOOPS"]+"/"; g=np.random.default_rng(1); S=44100; o=open(W+"ctl.tsv","w"); os.makedirs(W+"ctl",exist_ok=True); n=S*146; t=np.arange(n)/S
loop=np.tile(g.normal(size=round(7.3*S)),20)[:n]; beat=sum(np.sin(2*np.pi*f*t) for f in (220,277.2,329.6,1500))*np.exp(-(t%.5)*8)+.3*g.normal(size=n)
for k,x in (("ctlLOOP",loop),("ctlBEAT",beat),("ctlNOISE",g.normal(size=n))):
    x=(x/np.abs(x).max()*.8).astype("f4"); subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(S),"-ac","1","-i","-","-c:a","libvorbis","-b:a","96k",W+"ctl/%s.ogg"%k],input=x.tobytes(),check=True); o.write("%s\t146\t1\t0\t%sctl/%s.ogg\n"%(k,W,k))
