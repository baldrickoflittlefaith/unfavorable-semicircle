import sys,pickle; sys.path.insert(0,sys.argv[1]); from lib import *
O=pickle.load(open(R+"/nonchar.pkl","rb")); sr=4000
import glob
for nm in ("DELOCK","REDLOC"):
    f=[l.rstrip("\n").split("\t") for l in open(R+"/files.tsv") if nm in l and (nm!="REDLOC" or "REDLOC" in l)][0]; ch=int(f[1]); x=np.fromfile(f[0],np.int16).reshape(-1,ch).mean(1); N=1<<21
    C=Chunk(x,N,sr,(90,1900),0,len(x)); print(nm,len(x)/sr)
    for k,v in O.items():
        if 20 in v[1] or v[0]=="nameless":
            a=v[4][:int(3.9*16000)]; t=resamp(a,16000,sr); r=C.ncc(np.fft.rfft(t,N),len(t)); i=int(r.argmax()); q=r.copy(); q[max(0,i-2000):i+2000]=0; print(k,v[0],v[2],"t=%.3f r=%.3f next %.3f @%.1f"%(i/sr,r[i],q.max(),q.argmax()/sr))
