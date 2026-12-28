"""Second stage under order errors: longest chain (build/chain_deep = chain_check_deep.c) for planted letters seen in the old and
the new order.  The window is the one cpu_score finds best for the planted step.  usage: order_chain.py PART NPARTS TMPDIR"""
import sys,os,subprocess
from order_plant import plant
part,nparts,tmp=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; env=dict(os.environ,OMP_NUM_THREADS='1'); job=0
N=['nice','-n','19']
def chain(f,seed,k,w): return subprocess.run(N+['build/chain_deep',f],input=f"{seed} {k} {w}\n",capture_output=True,text=True).stdout.split('chain ')[1].split()[0]
for ci,(s,k,l) in enumerate([(s,k,l) for s in ('4','7','16') for k in (1,2,4) for l in (0.10,0.25,0.35)]):
    for tr in range(3):
        for view in ('old','new'):
            job+=1
            if job%nparts!=part: continue
            seed=5000101+ci*3+tr; f=f"{tmp}/oc_{part}.txt"; open(f,'w').writelines(plant('letters',[s],seed,l,k,0,1,view))
            o=subprocess.run(N+['build/cpu_score',f,str(seed),'1','8250','raw'],capture_output=True,text=True,env=env).stdout.split()
            w=int(o[19+k]); print('letters',s,k,l,view,seed,o[k],w,chain(f,seed,k,w),flush=True)
if part==0:
    for i,seed in enumerate((11,222,3333,44444,555555,6666666)):
        for f in ('real.txt','real_best.txt'): print('control',f,seed,1+i%4,chain(f,seed,1+i%4,3),flush=True)
