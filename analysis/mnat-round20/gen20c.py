"""gen20c.py WORK : is the return at 1574 and 1874 s real? How far does it reach, and do the strengths of the multiples agree there as well?"""
import sys,numpy as np; from course import *; from scipy.io import wavfile
C=np.load(sys.argv[1]+'/course.npy').astype(float); dt=H/R; z=np.exp(2j*np.pi*C/B)
def like(s,a,b,L): i,j,n=(int(v/dt) for v in(a,b,L)); u=z[s][i:i+n]; w=z[s][j:j+n]; k=min(len(u),len(w)); return abs((np.conj(u[:k])*w[:k]).mean()), abs(u.mean()),abs(w.mean())
print('distance: likeness of 20 s from 1574 s against 1874 s + x, side 0 / side 1'); print(' '.join('%+.1f:%.2f/%.2f'%(x,like(0,1574,1874+x,20)[0],like(1,1574,1874+x,20)[0]) for x in np.arange(-3,3.1,.5)))
print('by 10 s: start, likeness on both sides, own steadiness of either piece (1 = one held note)')
for a in range(1534,1634,10): print(a,'%.2f %.2f | %.2f %.2f'%(like(0,a,a+300,10)[0],like(1,a,a+300,10)[0],*like(0,a,a+300,10)[1:]))
