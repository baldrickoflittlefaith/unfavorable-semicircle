"""smoke.py : does the program find what it should in noise? (no sound of the project is used)"""
from lib import *; import resource,time
g=np.random.default_rng(1); x=g.normal(size=n); t=np.arange(n)
for k,y in (("noise",x),("modulated",x*(1+.2*np.cos(2*np.pi*t/L0))),("tone",x+.05*np.sin(2*np.pi*t/L0)),("tone, overloaded",np.clip(x+1*np.sin(2*np.pi*t/L0),-.3,.3))): a=time.time(); r,_=measure(y,SR); print(k,{q:r[q] for q in("curve","M","Mr","Wlow","Wlr","Wband","Wbr","Kr")},round(time.time()-a,1),"s",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000,"MB",flush=True)
