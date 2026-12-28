import numpy as np,subprocess,sys,re,glob,json
from concurrent.futures import ThreadPoolExecutor
S,P=sys.argv[1:]
num=lambda f:int(re.search(r"(?:BROTHER|BELT) (\d+)",f)[1])
sets={"brother":sorted(glob.glob(P+"/stabilitory-newing-BROTHER/*.webm"),key=num),"belt":sorted(glob.glob(P+"/stabilitory-newing-BELT/*.mp4"),key=num),"rate":[P+"/one-offs/stabilitory-newing/RATE.webm"]}
def cnt(f):
    b=subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",f,"-map","0:v:0","-fps_mode","passthrough","-pix_fmt","gray","-f","rawvideo","-"],stdout=subprocess.PIPE,check=True).stdout
    a=np.frombuffer(b,np.uint8).reshape(-1,50,50); w=a>=128
    return w[:,:38].sum(1).astype(np.uint8), w.any(2).mean(0), len(a)
for k,fs in sets.items():
    with ThreadPoolExecutor(8) as ex: r=list(ex.map(cnt,fs))
    c=np.concatenate([x[0] for x in r]); np.save(f"{S}/ref7/my_{k}.npy",c); np.save(f"{S}/ref7/len_{k}.npy",[x[2] for x in r])
    print(k,len(fs),"files frames",len(c),"lens",sorted(set(x[2] for x in r)),"max count",c.max(),"white rows",np.flatnonzero(np.mean([x[1] for x in r],0)>.5)[[0,-1]])
