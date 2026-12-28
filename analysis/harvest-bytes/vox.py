"""Shared: points, code search, codes to numbers. Run in WORK (p.i16 from points5k.py, adpcm.so)."""
import numpy as np, ctypes as C, os
L=C.CDLL(os.path.abspath("adpcm.so")); f32=np.ctypeslib.ndpointer(np.float32,flags="C"); u8=np.ctypeslib.ndpointer(np.uint8,flags="C")
L.search.argtypes=[C.c_int,f32,f32,C.c_long,C.c_float,C.c_int,C.c_int,C.c_float,u8,f32]; L.decode.argtypes=[C.c_int,u8,C.c_long,f32,C.c_int,C.c_int]
P5=np.memmap("p.i16",np.int16,"r")
def search(z,sig=30.,B=48,kind=0,start=1,prior=0.,w=None):
    z=np.ascontiguousarray(z,np.float32); o=np.zeros(len(z),np.uint8); f=np.zeros(len(z),np.float32); L.search(kind,z,np.ones(len(z),np.float32) if w is None else np.ascontiguousarray(w,np.float32),len(z),sig,B,start,prior,o,f); return o,f
def decode(c,kind=0,p=0,ix=0): c=np.ascontiguousarray(c,np.uint8); o=np.zeros(len(c),np.float32); L.decode(kind,c,len(c),o,p,ix); return o
def numbers(c,start,big=False,swap=False):
    """codes -> two channels of 16-bit numbers"""
    c=c[start:]; c=c[:len(c)//8*8].reshape(-1,2).astype(int); b=c[:,1]*16+c[:,0] if swap else c[:,0]*16+c[:,1]; b=b.reshape(-1,2,2); v=b[:,:,0]*256+b[:,:,1] if big else b[:,:,1]*256+b[:,:,0]; return np.where(v>32767,v-65536,v)
def rough(v): v=v.astype(float); return float(np.sqrt(((v[1:-1]-(v[:-2]+v[2:])/2)**2).mean(0)/(v.var(0)+1)).mean())
