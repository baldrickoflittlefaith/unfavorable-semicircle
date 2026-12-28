import re,numpy as np
def load(BS):
    t=open(BS+"/src/noise.c").read(); return [int(x,0) for x in re.findall(r"0x[0-9A-Fa-f]+|\d+",t[t.index("hash[512] = {")+13:].split("}")[0])]
K=(1<<48)-1
def start(s,h):
    f=lambda q:((((((q&0xffffffff)<<16)|0x330E)*0x5DEECE66D+0xB)&K)>>17)&0xffffffff
    s=f(s+h[s&255]); s=f(s+h[s&255]); return (((s+h[s&255])&0xffffffff)<<16)|0x330E
def coef(N):
    a=np.empty(N,np.uint64); c=np.empty(N,np.uint64); x,y=1,0
    for i in range(N): x=(x*0x5DEECE66D)&K; y=(y*0x5DEECE66D+0xB)&K; a[i]=x; c[i]=y
    return a,c
def rnd(X,co,N=None): a,c=co; return (((a*np.uint64(X)+c)&np.uint64(K))>>np.uint64(17)).astype(float)/2**31
