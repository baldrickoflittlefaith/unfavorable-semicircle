"""The knock-out left out of shapes_low.py: both halves of the low byte of channel 1 replaced by those of other frames.   python low_byte.py > low_byte.txt"""
from shapes_low import *
q=np.load("plow.npy"); p,sg=q[:4],q[4]; O=np.load("sweep.npy")
for nm,L in (("nothing replaced",None),("whole low byte, the pair kept together",[0,1])): print(nm,[tuple(round(v,3) for v in scores(calc(rows(k),k,p,sg,ko=L),rows(k))) for k in (0,200,400,600)])
g=O[O[:,1]>.3]; print("pieces of the sweep over 0.3: %d, middle value %.3f; moved by 7 rows, middle value %.3f"%(len(g),np.median(g[:,1]),np.median(g[:,2])))
for t,a,b in g: s=int(t*70.56); print("%d:%02d:%02d %.2f"%(s//3600,s//60%60,s%60,a),end="  ")
print()
