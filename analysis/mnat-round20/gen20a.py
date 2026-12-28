"""gen20a.py WORK : control of the pitch course, then GEN's course (both sides) saved in WORK"""
import sys,numpy as np; from course import *; from scipy.io import wavfile
rng=np.random.default_rng(20); ok=[]
for i in range(20):
    x,q=made(rng); c=course(x); tr=q[(np.arange(len(c))*H+N//2)]; e=(c/B-np.log2(tr/45)+.5)%1-.5; ok.append((np.abs(e)<np.log2(1.03)).mean())
print('made sounds: share of moments within 3%, folded: median',np.median(ok).round(3),'lowest',min(ok).__round__(3),'| 0.9 or more in',sum(o>=.9 for o in ok),'of 20')
r,x=wavfile.read(sys.argv[1]+'/gen.wav'); C=[]
for s in (0,1):
    Q=score(spec(x[:,s])); c=path(Q); C.append(c); print('GEN side',s,'moments',len(c),'score on the path, median',np.median(Q[np.arange(len(c)),c]).round(3),'of the middle pitch',np.median(Q).round(3))
C=np.array(C); np.save(sys.argv[1]+'/course.npy',C); e=((C[0]-C[1])/B+.5)%1-.5
print('both sides alike within 3%:',(np.abs(e)<np.log2(1.03)).mean().round(3)); 
for s in range(0,2280,120): k=slice(int(s*R/H),int((s+120)*R/H)); print(s,(np.abs(e[k])<.0426).mean().round(2),'spread, half tones',(12*np.std(np.unwrap(C[0][k]/B*2*np.pi)/2/np.pi)).round(2),end=' | ')
