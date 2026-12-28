# many planted seeds per layout: share found
import subprocess,random,sys,os
from concurrent.futures import ThreadPoolExecutor
random.seed(11)
cases=[("letters",.35,1,16),("letters",.35,4,16),("letters",.25,8,16),("letters",.45,4,16),("letters",.35,4,3),("titles",.35,4,16),("titles",.35,8,16),("titles",.35,4,3)]
def run(a):
    (m,l,st,sn),k=a; q=random.Random(repr(a)).randrange(4000,137000000); seed=q*125//8; fn=f"q_{m}_{l}_{st}_{sn}_{k}.txt"
    open(fn,"w").write(subprocess.run([sys.executable,"-I","plant.py",m,str(seed),str(l),str(st),str(sn)],capture_output=True,text=True,check=True).stdout)
    lo=q//16*16; o=subprocess.run(["./f2",fn,str(lo),str(lo+16),"tick"],capture_output=True,text=True,env={"OMP_NUM_THREADS":"1"}).stdout; os.remove(fn)
    return f"seed {seed}" in o
jobs=[(c,k) for c in cases for k in range(12)]
with ThreadPoolExecutor(4) as e: res=list(e.map(run,jobs))
for c in cases: print(c,"found",sum(r for (d,_),r in zip(jobs,res) if d==c),"of 12")
