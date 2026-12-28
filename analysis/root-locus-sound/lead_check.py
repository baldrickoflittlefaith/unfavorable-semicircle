# Written separately: 20-second pieces of ROOT against the same moment of a LOCUS video, shifted by up to 2 s.  python -B lead_check.py ROOT LOCUS...
import sys,subprocess,numpy as np
from scipy.signal import correlate
def d(f,s,t): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(s),"-t",str(t),"-i",f,"-map","0:a:0","-ac","1","-ar","4000","-f","f32le","-"],capture_output=True).stdout,"<f4").astype(float)
for f in sys.argv[2:]:
    o=[]
    for s in (700,4321,9000,14000,20000,25500):
        a=d(sys.argv[1],s,20); b=d(f,s-2,24); c=correlate(b,a,"valid"); q=np.cumsum(np.r_[0,b*b]); e=q[len(a):]-q[:-len(a)]; v=c/np.sqrt(np.maximum(e,1e-12)*(a@a)); k=int(np.nanargmax(v)); o.append("%.3f at %+.3f s"%(v[k],k/4000-2))
    print(f.split("/")[-1],"|"," ; ".join(o))
