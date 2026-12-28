from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import sys,re,subprocess,numpy as np,csv
sys.path.insert(0,PROJECT + "/tools"); import transcribe as T
K=T.templates()
def seg(p,t,d):
    raw=subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(t),"-t",str(d),"-i",p,"-map","0:a:0","-ac","1","-ar",str(T.RATE),"-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).astype(float)
def hear(p,t,d):
    a=seg(p,t,d); T.sound=lambda *_: a
    return T.hear(None,K)[0][:3]
h,n=sys.argv[1:3]
for t in [1.15,417,738,1025,2108,4129,12076,15606,17073,22414,22832,23138,23585,23932]: print(t,[(c,round(r,2)) for r,c,_ in hear(h,max(0,t-1.5),4)])
M=dict(zip([679,1255,1462,1551,1690,1921,3160,3183,3254,3309,3399,3594,3778,3876,3972,4059,4269,4326],"DSQNBRKL32ZU96KFP3")); known=[10,2500,4990]
for k in known+list(M): print(k,M.get(k),[(c,round(r,2)) for r,c,_ in hear(n,max(0,k*5-1),6.5)][:3])
