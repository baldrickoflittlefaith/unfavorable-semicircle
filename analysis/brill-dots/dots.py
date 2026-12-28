"""The dot rule, used by every other script (import). A dot is a pixel over T from the background and over S times the strongest pixel within 2 of it."""
import numpy as np
T,S=10,.3   # chosen by tune.py on simulated videos
def near(a,r=2):
    """largest value in the (2r+1) square round each pixel, for n x 50 x 50"""
    p=np.pad(a,((0,0),(r,r),(r,r))); o=a.copy()
    for i in range(2*r+1):
        for j in range(2*r+1): np.maximum(o,p[:,i:i+50,j:j+50],out=o)
    return o
def load(f):
    M=np.load(f)['m'].astype(np.float32)/100; return M[:,:2500].reshape(-1,50,50),M[:,2500:3125].reshape(-1,25,25),M[:,3125:].reshape(-1,25,25)
def find(Y,t=None,s=None):
    """video, place (row*50+column), brightness minus background, background"""
    t=T if t is None else t; s=S if s is None else s; out=[]; b=np.median(Y.reshape(len(Y),-1),1)
    for i in range(0,len(Y),2000):
        d=Y[i:i+2000]-b[i:i+2000,None,None]; a=abs(d); v,r,c=np.nonzero((a>t)&(a>=s*near(a))); out.append((v+i,r*50+c,d[v,r,c]))
    v,q,d=(np.concatenate(x) for x in zip(*out)); return v,q,d,b
def strata(b,num,ok):
    """20 equal groups by background brightness in each of the two parts of the series, coded differently (up to and after BRILL 21001)"""
    o=np.zeros(len(ok),int); r=np.random.default_rng(1).random(len(ok))*.01
    for p in (0,1): k=np.flatnonzero((num[ok]>21001)==p); o[k]=p*20+np.argsort(np.argsort(b[ok[k]]+r[k]))*20//max(len(k),1)
    return o
def within(part,g):
    """a shuffle that keeps each item in its own part"""
    p=np.arange(len(part))
    for t in (0,1): i=np.flatnonzero(part==t); p[i]=i[g.permutation(len(i))]
    return p
