"""Shared by controls.py, search.py and kinds.py: LOCK's list, a file's list, and the laying of one on the other. The two C files are compiled into WORKFOLDER first (their first lines say how)."""
import ctypes, numpy as np
B=11815.4; P=B/160; FIRST=140; QUIET=.02; LIKE=.7
def ptr(a): return a.ctypes.data_as(ctypes.c_void_p)
class Tools:
    def __init__(s,W): s.q=ctypes.CDLL(W+"/seq.so"); s.p=ctypes.CDLL(W+"/place.so"); s.q.seq.argtypes=[ctypes.c_void_p,ctypes.c_long,ctypes.c_double,ctypes.c_float]+[ctypes.c_void_p]*3; s.p.place.argtypes=[ctypes.c_void_p]*2+[ctypes.c_long]+[ctypes.c_void_p]*2+[ctypes.c_long]*2+[ctypes.c_void_p]
    def file(s,a,o):
        n=(len(a)-o)//33; b=np.ascontiguousarray(a[o:o+33*n]); c=np.zeros(n,"u1"); q=np.zeros(n,"u1"); l=np.zeros(n,"<i2"); s.valid=s.q.seq(ptr(b),n,QUIET,LIKE,ptr(c),ptr(q),ptr(l)); return c,q,l
    def back(s,c,q): return np.r_[np.uint8(0),c[:0:-1]].astype("u1"),q[::-1].copy()
    def place(s,L,F,least): o=np.zeros(8); s.p.place(ptr(L[0]),ptr(L[1]),len(L[0]),ptr(F[0]),ptr(F[1]),len(F[0]),least,ptr(o)); return o
def heard(path):
    """changed and silent blocks of a sound, as in analysis/lock-right/screen.py"""
    x=np.fromfile(path,"<f4").reshape(-1,2)[:,1].astype(float); c=np.r_[0,np.cumsum(x)]; e=np.arange(15*P,len(x),P); v=np.diff(np.interp(e,np.arange(len(c)),c))/P; v[1:]-=.9535*v[:-1]; v=np.convolve(v,np.ones(3)/3,"same"); b=v[:len(v)//160*160].reshape(-1,160)
    E=np.sqrt((b*b).sum(1)); q=E<QUIET; o=np.zeros(len(b),"u1"); r=(b[1:]*b[:-1]).sum(1)/np.maximum(E[1:]*E[:-1],1e-12); o[1:]=np.where(q[1:]&q[:-1],0,np.where(q[1:]!=q[:-1],1,r<LIKE)); return o,q.astype("u1")
