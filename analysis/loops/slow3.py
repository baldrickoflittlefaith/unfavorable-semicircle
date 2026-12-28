"""Controls for the search at 8 to 32 times slower, then the search.  LOOPS=... HE=... python -B slow3.py FOND.f32"""
import os,sys,subprocess,numpy as np; W=os.environ["LOOPS"]+"/"; x=np.fromfile(sys.argv[1],"f4").reshape(-1,2)[100*44100:430*44100,0]; o=open(W+"ctl3s.tsv","w")
for q in (15.74,24):
    k="ctl3_%.4f"%q; f=W+"ctl/%s.ogg"%k; subprocess.run(["nice","ffmpeg","-v","error","-y","-f","f32le","-ar","44100","-ac","1","-i","-","-af","asetrate=%d,aresample=22050"%round(44100/q),"-c:a","libvorbis","-q:a","4",f],input=x.tobytes(),check=True); o.write("%s\t%.1f\t1\t0\t%s\n"%(k,330*q,f))
