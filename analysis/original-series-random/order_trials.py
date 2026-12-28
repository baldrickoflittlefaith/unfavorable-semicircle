"""Planted letters and digits under order errors, scored by cpu_score (processor copy of gpu_search.cu, plus clock_steps.c's first
2048 draws).  One line per trial: mode season step loss tau view seed, best window count for that step, first-2048 count for that step.
usage: order_trials.py PART NPARTS TMPDIR > order_trials_A_PART.txt   (build/cpu_score must exist; run in this folder)"""
import sys,os,subprocess,itertools
from order_plant import plant
part,nparts,tmp=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
cells=[('letters',s,k,l,1,v) for s in ('4','5','7','16','13') for k in (1,2,4,6) for l in (0.10,0.25,0.35,0.45,0.55) for v in ('old','new')]
cells+=[('letters',s,k,l,2,'new') for s in ('4','5','7','16','13') for k in (1,2,4,6) for l in (0.10,0.25,0.35,0.45,0.55)]
cells+=[('digits','17',k,l,t,v) for k in (1,3,6) for l in (0.0,0.05,0.10,0.25) for t,v in ((1,'old'),(1,'new'),(2,'new'))]
TRIALS=6; job=0
for ci,(mode,s,k,l,tau,view) in enumerate(cells):
    for tr in range(TRIALS):
        job+=1
        if job%nparts!=part: continue
        seed=1000101+(ci-1 if view=='new' else ci)*TRIALS+tr     # old and new (tau 1) share the seed, the truth and the losses
        if tau==2: seed=3000101+ci*TRIALS+tr
        f=f"{tmp}/ot_{part}.txt"; open(f,'w').writelines(plant(mode,[s],seed,l,k,0,tau,view))
        o=subprocess.run(['nice','build/cpu_score',f,str(seed),'1','8250','raw'],capture_output=True,text=True,env=dict(os.environ,OMP_NUM_THREADS='1')).stdout.split()
        bst=list(map(int,o[1:18])); e=list(map(int,o[30:38])); eg=int(o[-1])
        if mode=='letters': w,fst=bst[k-1],e[k-1]
        else: w,fst=bst[8+k],eg
        print(mode,s,k,l,tau,view,seed,w,fst,flush=True)
