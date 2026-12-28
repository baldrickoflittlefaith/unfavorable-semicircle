"""sound.py ITEMS.tsv OUT.tsv: seconds of each soundtrack that have sound (1 s blocks whose rms around their own mean is above -60 dB, and above -80 dB, of full scale, any channel)"""
import sys,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
def f(l):
    i,sr,ch,dur,n,nm,p=l.rstrip("\n").split("\t"); ch=int(ch); s=np.zeros(3)
    raw=p.endswith(".s16"); sr=int(sr); a=["-f","s16le","-ar",str(sr),"-ac",str(ch)] if raw else []
    r=sr if raw else 16000
    q=subprocess.Popen(["ffmpeg","-nostdin","-v","error","-threads","1",*a,"-i",p,"-map","0:a:0","-ar",str(r),"-ac",str(ch),"-f","f32le","-"],stdout=subprocess.PIPE)
    while b:=q.stdout.read(r*ch*4*60):
        x=np.frombuffer(b[:len(b)//(4*ch)*4*ch],np.float32).reshape(-1,ch)
        for k in range(0,len(x),r):
            v=x[k:k+r].std(0).max(); s+=np.array([1,v>1e-3,v>1e-4])*len(x[k:k+r])/r
    return f"{i}\t{nm}\t{s[0]:.1f}\t{s[1]:.1f}\t{s[2]:.1f}\n",s
R=list(T(2).map(f,open(sys.argv[1]))); open(sys.argv[2],"w").write("id\tname\tseconds\tabove_-60dB\tabove_-80dB\n"+"".join(r[0] for r in R)); print("hours",sum(r[1] for r in R)/3600,len(R))
