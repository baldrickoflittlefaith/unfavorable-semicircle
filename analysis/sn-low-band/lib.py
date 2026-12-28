"""Common parts. One video of each of the 11 soundtracks of ⊕BROTHER, and ⊕RATE. Sound at 44,100 a second, as stored."""
import numpy as np, subprocess, glob, pathlib, sys, resource
resource.setrlimit(resource.RLIMIT_AS,(2900<<20,2900<<20))        # stops itself at 2.9 GB
P=pathlib.Path(__file__).resolve().parents[2]; SR=44100; REP=[0,1,2,4,5,16,13,15,32,45,48]
W=pathlib.Path(__file__).resolve().parents[2]/"work/sn-low-band"; W.mkdir(parents=True,exist_ok=True)
def name(k): return str(P/"one-offs/stabilitory-newing/RATE.webm") if k=="RATE" else glob.glob(str(P/f"stabilitory-newing-BROTHER/⊕ BROTHER {k}-*.webm"))[0]
def load(k):
    f=name(k) if not str(k).startswith("/") else k
    return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",f,"-map","0:a:0","-ac","2","-ar",str(SR),"-f","f32le","-"],stdin=subprocess.DEVNULL,capture_output=True,check=True).stdout,"<f4").reshape(-1,2).T
