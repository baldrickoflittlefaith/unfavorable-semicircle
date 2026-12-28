"""Control of step 3b: 40 s of RETIO and 40 s of BROTHER 12 (left), overloaded to two levels, 1 tick in 200 turned over; must be found by known_waves.py.  python -B known_control.py WORK"""
import os,sys,subprocess,numpy as np
W=sys.argv[1]+"/"; P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/"; g=np.random.default_rng(1); o=[]
for f,t in (("one-offs/second-channel/RETIO-80pIrtSdFsU.webm",60),("stabilitory-newing-BROTHER/⊕ BROTHER 12-zTUenulqeQ0.webm",60)):
    x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(t),"-t","40","-i",P+f,"-af","pan=mono|c0=c0","-ar","44100","-f","f32le","-"],capture_output=True).stdout,"f4"); y=np.where(x>=np.median(x),1,-1).astype("f4"); y[g.random(len(y))<.005]*=-1; o.append(y)
np.concatenate(o).tofile(W+"ctlk.f32")
