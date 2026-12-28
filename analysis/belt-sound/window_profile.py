"""python3 -I profile.py WORK A B OFFSET: score and drift of every 0.74 s window along one offset. '.' both silent, '!' one silent."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from overlap import *
w,A,B,o=sys.argv[1],*map(int,sys.argv[2:5]); p,n=prof(belt(A,w),belt(B,w),o)
print(f'{A}->{B} {o} overlap {n/SR:.1f}s')
for c in (0,1):
    q=p[p[:,1]==c]; print(' ch',c)
    for i in range(0,len(q),12):
        print(f'  {q[i,0]/SR:6.1f}',' '.join('   .    ' if np.isnan(s) else ('   !    ' if s==0 else f'{s:.2f}{int(l):+4d}'[:9].ljust(8)) for _,_,s,l in q[i:i+12]))
