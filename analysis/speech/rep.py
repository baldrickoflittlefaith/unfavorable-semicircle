import sys,glob; sys.path.insert(0,sys.argv[1]); from lib import *
rx=sys.argv[2:]
for f in sorted(glob.glob(R+"/out/*.npz")):
    nm=os.path.basename(f)[:-4]
    if rx and not any(r in nm for r in rx): continue
    z=np.load(f); P=z["ch"]; 
    for w in(0,1):
        for c in range(4):
            q=P[(P[:,0]==w)&(P[:,1]==c)]; q=q[(q[:,4]>(.7 if w==0 else .3))&(q[:,4]-q[:,5]>.08)]; q=q[np.argsort(q[:,2])]
            if len(q): print(nm[:30],"raw" if w==0 else "white","MLRD"[c],len(q)," ".join("%s@%.2f(%.2f)"%(AL[int(p[3])],p[2],p[4]) for p in q[:40]))
