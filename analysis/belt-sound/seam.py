"""python3 -I seam.py WORK: where exactly 15 stops and 9 starts, measured against 2 in 10 ms steps (score of each 30 ms, no drift allowed)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
w=sys.argv[1]; A,B,C=(f32(belt(n,w)) for n in (15,2,9)); P2=14677000; P9=P2+1658485; L=len(A)
print('sample length of 15',L,'; 9 starts at',P9)
for t in range(P9-6*441,L+6*441,441):
    row=[]
    for X,o in ((A,0),(C,P9)):
        i=t-o
        if i<0 or i+1323>len(X): row.append('   -        '); continue
        x=np.diff(X[i:i+1323,0]); y=np.diff(B[t-P2:t-P2+1323,0]); row.append(f'{float(x@y)/float(np.sqrt((x@x)*(y@y))+1e-12):+.2f} rms{np.sqrt((X[i:i+1323,0]**2).mean()):.4f}')
    print(t-P9,'15:',row[0],' 9:',row[1])
