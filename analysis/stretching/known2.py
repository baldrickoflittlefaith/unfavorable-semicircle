"""The second test in CHECKS.txt. known2.py WORK PART"""
import sys,os,shutil; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from make import *; import marks
W,part=sys.argv[1],int(sys.argv[2]); T=f'{W}/tmp2{part}'; os.makedirs(T,exist_ok=True); rng=np.random.default_rng(3); S=('greensleeves','alsavoice','fdr'); jobs=[]
for g,how,n in (('A','paul',10),('B','paul',10),('C','none',5),('C','fine',5),('C','rubber2',5),('C','rubber3',5)):
    for i in range(n): jobs.append((g,S[i%3],how,float(np.round(np.exp(rng.uniform(np.log(1.5),np.log(20))),2)),int(rng.choice([2048,4096])) if g=='A' else 2048,('aac','vorbis')[i//3%2],float(rng.uniform(0,.5)),int(rng.integers(1<<30))))
for i,(g,src,how,s,half,c,at,seed) in enumerate(jobs):
    if i%2!=part: continue
    secs=60 if g=='A' else 15; s=1. if how=='none' else s; x=np.load(f'{W}/{src}.npy'); L=min(int(secs*SR/s+4*half+SR),int(len(x)*.5) if s<2 and secs==60 else len(x)); a=int(at*(len(x)-L)); y=codec(stretch(x[a:a+L],how,s,T,np.random.default_rng(seed),half)[:secs*SR],c,T).astype(float)
    print(KIND[how],how+' '+g,src,s,half if how=='paul' else '-',c,marks.line(*marks.allmarks(y)),sep='\t',flush=True)
shutil.rmtree(T)
