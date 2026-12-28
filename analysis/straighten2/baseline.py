"""Both present programs on the test cases (see CHECKS.txt); positions saved, nothing chosen. Can be stopped and begun again."""
from cases import *; import time
os.makedirs(T2+'/base',exist_ok=True)
def jobs():
    for w in ('brill','test'):
        for nm,l,x,t in sets(w): yield f'{w}-{nm}-{l}',x,t
    for nm,l,x,t in sets('test',(.35,),order='4'):
        if nm<'t12': yield f'clock4-{nm}-{l}',x,t
if __name__=="__main__":
    from present import *
    for k,x,t in jobs():
        f=f'{T2}/base/{k}.npz'
        if os.path.exists(f): continue
        s=time.time(); a=new(x,100); b=old(x,100); np.savez(f,new=a,old=b,true=t); print(k,'%.0fs'%(time.time()-s),flush=True)     # no score is shown before the new method is frozen
