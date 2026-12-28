#!/usr/bin/env python3
"""Is there a column grid? python3 -I hs_columns.py 'file|channel|start|length' CURVES.npz   Curves forced to be straight lines between knots a column apart, 25-90 ms, 5 offsets each; held-out error."""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import sys,numpy as np; sys.path.insert(0,PROJECT + "/analysis/signals/part2"); from envelopes import *
t,x=get(sys.argv[1],16); z=np.load(sys.argv[2]); R=[]
for D in np.arange(.02,.0901,.0025):
    r=[held(t+o*D,x,z["F"],z["P"]-2*np.pi*z["F"]*o*D,D,1e-6)[0] for o in np.arange(0,1,.2)]; R.append((D,min(r),np.argmin(r)*.2)); print("column %.4f s  held-out best offset %.4f (%.1f), median %.4f"%(D,min(r),np.argmin(r)*.2,np.median(r)),flush=True)
