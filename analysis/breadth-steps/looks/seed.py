import re,sys,numpy as np
BS=sys.argv[1]+"/bs"; t=open(BS+"/src/noise.c").read(); h=[int(x,0) for x in re.findall(r"0x[0-9A-Fa-f]+|\d+",t[t.index("hash[512] = {")+13:].split("}")[0])]; print(len(h)); K=(1<<48)-1
def nxt(q): X=((q&0xffffffff)<<16)|0x330E; X=(0x5DEECE66D*X+0xB)&K; return (X>>17)&0xffffffff
def start(s):
    s=(nxt(s+h[s&255])); s=nxt(s+h[s&255]); return (s+h[s&255])&0xffffffff
print("control seed 7 ->",start(7)); T=(1707707254,3855190902)
S=np.arange(1<<20,dtype=np.uint64); H=np.array(h,dtype=np.uint64)
def nv(q): X=((q&np.uint64(0xffffffff))<<np.uint64(16))|np.uint64(0x330E); X=(np.uint64(0x5DEECE66D)*X+np.uint64(0xB))&np.uint64(K); return (X>>np.uint64(17))&np.uint64(0xffffffff)
for b in range(4096):
    s=S+np.uint64(b<<20); q=nv(s+H[(s&np.uint64(255)).astype(int)]); q=nv(q+H[(q&np.uint64(255)).astype(int)]); q=(q+H[(q&np.uint64(255)).astype(int)])&np.uint64(0xffffffff)
    for w in np.flatnonzero((q==T[0])|(q==T[1])): print("seed",int(s[w]),"start",int(q[w]),flush=True)
