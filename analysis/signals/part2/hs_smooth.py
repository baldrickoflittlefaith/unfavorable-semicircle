from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import sys,numpy as np;sys.path.insert(0,PROJECT + "/analysis/signals/part2")
from declip import *
t,x=get(sys.argv[1],8)
F=70.1*1.628**np.arange(-3,5)
for km in(.012,.02,.03):
    for lam in(.02,.2,2,20): print(km,lam,"%.4f %.4f"%held(t,x,F,km=km,lam=lam),flush=True)
