"A look at each stripe row: its colour shares beside DUAL's row average.   python -B analysis/golden-stripes/rows.py PICS.npz"
from common import *
F=feats(D.mean(1))
print("row | shares: "+", ".join(NAMES)+", other | DUAL's row average: red green blue | hue sat light")
for i,y in enumerate(Y): print(y,"|"," ".join("%.2f"%(lab[i]==k).mean() for k in range(5)),"%.2f"%(lab[i]<0).mean(),"|"," ".join("%3d"%v for v in F[y][:3]),"|"," ".join("%3d"%v for v in F[y][3:6]))
