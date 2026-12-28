"""python3 -B sample.py AVG.npz LIST.txt OUT.npz N : N real videos (seed 1): background and quality step of the first frame, for simulate.py"""
import sys,subprocess,re,numpy as np
from concurrent.futures import ThreadPoolExecutor
F=open(sys.argv[2]).read().split('\n')[:-1]; pick=np.sort(np.random.default_rng(1).choice(len(F),int(sys.argv[4]),replace=False))
def qp(i):
    t=subprocess.run(['ffmpeg','-hide_banner','-nostdin','-i','file:'+F[i],'-an','-c','copy','-frames:v','4','-bsf:v','trace_headers','-f','null','-'],capture_output=True,text=True,errors='replace').stderr
    a=re.findall(r'pic_init_qp_minus26.*= (-?\d+)',t); b=re.findall(r'slice_qp_delta.*= (-?\d+)',t); return [26+int(a[0])+int(b[0]),26+int(a[0])+int(b[1])]
with ThreadPoolExecutor(1) as p: Q=np.array(list(p.map(qp,pick)))
np.savez_compressed(sys.argv[3],pick=pick,qp=Q); print(np.unique(Q[:,0],return_counts=True),np.bincount(Q[:,1]-Q[:,0]+30).nonzero()[0]-30)
