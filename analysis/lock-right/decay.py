"""How fast do the smooth slopes in the right channel fall back to zero? That gives the slow filter the sound went through after it was slowed down.
  python3 -I -B analysis/lock-right/decay.py LOCK.f32 > analysis/lock-right/decay.txt"""
import sys, numpy as np
R=48000; P=11815.4/160; x=np.fromfile(sys.argv[1],"<f4").reshape(-1,2)[:,1].astype(float); c=np.concatenate([[0],np.cumsum(x)]); e=np.arange(0,len(x),P); v=np.diff(np.interp(e,np.arange(len(c)),c))/P
print("A slope: 25 old samples or more that keep one sign, shrink at each step, and start above 0.3. Share kept per old sample, and the time to fall to 37%")
o=[]; i=0
while i<len(v)-26:
    j=i
    while j<len(v)-1 and v[j]*v[j+1]>0 and .85<v[j+1]/v[j]<1 and abs(v[j+1])>.02: j+=1
    if j-i>=25 and abs(v[i])>.3: o.append((np.log(abs(v[j]/v[i]))/(j-i),i,j-i))
    i=max(j,i+1)
r=np.exp([a[0] for a in o]); q=np.percentile(r,[10,25,50,75,90]); print(len(o),"slopes; share kept, 10/25/50/75/90 of 100:",*np.round(q,4)); print("median time to 37%%: %.1f old samples, %.1f ms, a cut-off of %.2f Hz"%(-1/np.log(q[2]),-1000/np.log(q[2])*P/R,-np.log(q[2])*R/P/2/np.pi))
