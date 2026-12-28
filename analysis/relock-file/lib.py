"""Common parts. RELOCK's sound on the clock of its content: silences out, joins at their exact (fractional) places."""
import numpy as np, subprocess, os
SR=44100; P=SR/61; S0,E0=138.99,259.48; L=P-(E0-S0)      # period, end and start of sounding pieces, sounding length, in samples (analysis/relock-inside/edges.txt)
SC=os.environ.get("SCRATCH",os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/work"); W=SC+"/relock-file"; OLD=SC+"/relock-inside"
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,"<f4").reshape(-1,2)
def restore(R,kept,edge=3):
    """content time u in samples; `edge` samples at each end of a piece carry the smear of the compression and are bridged by a line"""
    n=int(len(kept)*L); o=np.zeros((n,2),"f4"); U=[];X=[]
    for j,i in enumerate(kept):
        a=E0+i*P; s=int(np.ceil(a))+edge; e=int(np.floor(a+L))-edge; U.append(np.arange(s,e+1)-a+j*L); X.append(R[s:e+1])
    U=np.concatenate(U); X=np.concatenate(X)
    for c in (0,1): o[:,c]=np.interp(np.arange(n),U,X[:,c])
    return o
