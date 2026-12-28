"""python3 -B real.py OUT.npz : every dot of every BRILL video we hold, from frame 31 at 50 x 50 (brightness over 20 from the median)"""
import subprocess,glob,re,sys,os,numpy as np
from concurrent.futures import ThreadPoolExecutor
F=sorted((int(m[1]),f) for f in glob.glob('archive-org/first-channel-clips/brill/*.mp4') if (m:=re.search(r'BRILL (\d+)-',f)) and int(m[1])<29274)
def one(a):
    n,f=a
    b=subprocess.run(['ffmpeg','-v','error','-nostdin','-threads','1','-i','file:'+f,'-an','-frames:v','31','-pix_fmt','yuv420p','-f','rawvideo','-'],capture_output=True).stdout
    k=len(b)//3750
    if not k or len(b)%3750: return n,k,0,np.zeros(0,int),np.zeros(0,int)
    y=np.frombuffer(b[(k-1)*3750:(k-1)*3750+2500],np.uint8).astype(int); m=int(np.median(y)); q=np.flatnonzero(abs(y-m)>20)
    return n,k,m,q,y[q]-m
with ThreadPoolExecutor(3) as p: R=list(p.map(one,F))
L=[len(r[3]) for r in R]
np.savez_compressed(sys.argv[1],num=np.array([r[0] for r in R]),frames=np.array([r[1] for r in R]),back=np.array([r[2] for r in R]),count=np.array(L),cell=np.concatenate([r[3] for r in R]).astype(np.int16),diff=np.concatenate([r[4] for r in R]).astype(np.int16))
print(len(R),'read; frames',np.unique([r[1] for r in R],return_counts=True),'dots',sum(L))
