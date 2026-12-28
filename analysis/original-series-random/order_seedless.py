"""Seedless programs (js.c, lag_scan.py) on planted series seen in the old and the new order.  usage: order_seedless.py TMPDIR JSBIN"""
import sys,subprocess
from order_plant import plant
tmp,js=sys.argv[1],sys.argv[2]; N=['nice','-n','19']; env={'OMP_NUM_THREADS':'2'}
for f in ('real.txt','real_best.txt'):
    print('control js',f,subprocess.run(N+[js,f,'2','25'],capture_output=True,text=True,env=env).stdout.split('\n')[:2],flush=True)
    print('control lag',f,subprocess.run(N+['python3','lag_scan.py',f],capture_output=True,text=True).stdout.strip(),flush=True)
for s in ('4','16'):
    for k in (1,2):
        for l in (0.10,0.25):
            for tr in range(2):
                seed=7000101+tr+10*k+100*int(s)+int(l*1000)
                for view in ('old','new'):
                    f=f"{tmp}/os.txt"; open(f,'w').writelines(plant('minstd',[s],seed,l,k,0,1,view))
                    out=subprocess.run(N+[js,f,'2','25'],capture_output=True,text=True,env=env).stdout.split('\n')[k-1]
                    print('js',s,k,l,view,seed,out.split('longest chain ')[1].split()[0],flush=True)
FULL=['2','3','4','5','7','8','11','13','14','16']
for l in (0.10,0.25):
    for tr in range(2):
        for view in ('old','new'):
            f=f"{tmp}/os.txt"; open(f,'w').writelines(plant('letters',FULL,8000101+tr*20+int(l*100),l,1,0,1,view))
            print('lag',l,view,tr,subprocess.run(N+['python3','lag_scan.py',f],capture_output=True,text=True).stdout.strip(),flush=True)
