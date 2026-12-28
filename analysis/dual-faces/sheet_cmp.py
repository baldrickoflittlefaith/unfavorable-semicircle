"""X1: how many faces of the list come before the place where FEND ends, and box by box.  PYTHON -B sheet_cmp.py WORK OLDWORK"""
import sys, glob, os, numpy as np; from place import groups, BOX
W,O=sys.argv[1:3]; m=groups(W,"fend").mean(1); c=np.array(BOX["fend"][0]); oc=lambda x:((x>c)*[4,2,1]).sum(1); k=oc(m); print("FEND, last 200 groups' middles: average",m[-200:].mean(0).round(1),"greatest red",m[:,0].max().round(1)); print("%-16s"%"FEND",len(m),"by box",np.bincount(k,minlength=8))
for f in sorted(glob.glob(O+"/sheet-*.npz")):
    z=np.load(f); x=z["V"][z["F"]].mean(1); q=oc(x); print("%-16s"%os.path.basename(f)[6:-4],len(x),"by box",np.bincount(q,minlength=8),"blue",x[:,2].min().round(1),x[:,2].max().round(1),"centre of object",((x.min(0)+x.max(0))/2).round(1))
    h=np.histogram2d(x[:,0],x[:,1],bins=[16,16],range=[[0,256]]*2)[0]; 
a=np.histogram2d(m[:,0],m[:,1],bins=[16,16],range=[[0,256]]*2)[0]; print("FEND groups per square level, 16 x 16 fields:\n",(a/256).round(1)[:12])
z=np.load(O+"/sheet-8-SMOOTH.npz"); x=z["V"][z["F"]].mean(1); print("depth 8:\n",(np.histogram2d(x[:,0],x[:,1],bins=[16,16],range=[[0,256]]*2)[0]/256).round(1)[:12])
