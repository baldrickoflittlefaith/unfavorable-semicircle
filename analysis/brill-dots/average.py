"""python3 -B average.py OUT.npz LIST.txt [WORKERS] : mean of all frames of each video in LIST (one path a line), brightness and two colour planes, 50 x 50"""
import subprocess,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor
def one(f):
    b=subprocess.run(['ffmpeg','-v','error','-nostdin','-threads','1','-i','file:'+f,'-an','-fps_mode','passthrough','-pix_fmt','yuv420p','-f','rawvideo','-'],capture_output=True).stdout
    k=len(b)//3750
    if not k or len(b)%3750: return np.zeros(3750,np.uint16),0
    return np.rint(np.frombuffer(b,np.uint8).reshape(k,3750).mean(0)*100).astype(np.uint16),k
if __name__=='__main__':
    F=open(sys.argv[2]).read().split("\n")[:-1]
    with ThreadPoolExecutor(int(sys.argv[3]) if len(sys.argv)>3 else 2) as p: R=list(p.map(one,F,chunksize=1))
    np.savez_compressed(sys.argv[1],m=np.array([r[0] for r in R]),k=np.array([r[1] for r in R])); print(len(R),'videos; frames',np.unique([r[1] for r in R],return_counts=True))
