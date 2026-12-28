"""Controls for step 3. FOND's left channel played by us at the speeds used; DELOCK overloaded by us to two levels; pieces of HARVEST and REDLOC as passages.  LOOPS=workfolder python -B controls3.py FOND.f32(2 channels)"""
import os,sys,subprocess,numpy as np; W=os.environ["LOOPS"]+"/"; P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/"; o=open(W+"ctl3.tsv","w"); x=np.fromfile(sys.argv[1],"f4").reshape(-1,2)[:,0]
for q in (1.523,2,2.0503,2.205,4.41,70.56,1/1.523,.5,1/2.0503,1/2.205,1/4.41,1/70.56,3.3,.37):
    y=x if q<1 else x[100*44100:430*44100]; k="ctl3_%.4f"%q; f=W+"ctl/%s.ogg"%k
    subprocess.run(["nice","ffmpeg","-v","error","-y","-f","f32le","-ar","44100","-ac","1","-i","-","-af","asetrate=%d,aresample=44100"%round(44100/q) if q<70 else "asetrate=625,aresample=22050","-c:a","libvorbis","-q:a","4",f],input=y.tobytes(),check=True); o.write("%s\t%.1f\t1\t0\t%s\n"%(k,len(y)/44100*q,f))
o.close(); L={l.split("\t")[0]:l.rstrip("\n").split("\t")[4] for l in open(W+"list.tsv")}
def rd(k,a,t): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(t),"-i",P+L[k],"-map","0:a:0","-ac","1","-ar","44100","-f","f32le","-"],capture_output=True).stdout,"f4")
rd("f37feab9",20115+100,100).tofile(W+"p_harvest.f32"); rd("cd92ddab",20,200).tofile(W+"p_redloc.f32"); d=rd("638dfa2d",40,100); y=np.clip(d*300,-1,1); y.astype("f4").tofile(W+"p_delock.f32")
