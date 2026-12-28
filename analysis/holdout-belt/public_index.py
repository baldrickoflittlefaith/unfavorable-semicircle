"""public_index.py OUT DIRS : the index (bytes) of every public package held. Counts printed only."""
import sys,os,struct,pickle,hashlib,re
up=lambda w:bytes(c+1 for c in w.encode()).decode("latin1").encode("utf-16le"); K=up("FindInBlueprintManager"); out={}; n=0
for d in sys.argv[2:]:
    for r,_,fs in os.walk(d):
        for f in fs:
            p=os.path.join(r,f)
            if os.path.islink(p) or not 2000<os.path.getsize(p)<60e6: continue
            with open(p,"rb") as g:
                if g.read(4)!=b"\xc1\x83\x2a\x9e": continue
                b=b"\xc1\x83\x2a\x9e"+g.read()
            n+=1; i=b.find(K)
            if i<0: continue
            a=i
            while a>=2 and b[a-1]<=1 and b[a-2:a]!=b"\0\0": a-=2
            e=i
            while e+1<len(b) and b[e+1]<=1 and b[e:e+2]!=b"\0\0": e+=2
            u=struct.unpack("<%dH"%((e-a)//2),b[a:e]); s=bytes((c-1)&255 for c in u); h=hashlib.sha1(s).digest()
            if len(s)>1500 and h not in out: out[h]=(struct.unpack("<i",b[12:16])[0],s,len(b),a, e>=len(b)-2)
pickle.dump(list(out.values()),open(sys.argv[1],"wb")); L=sorted(len(v[1]) for v in out.values()); print(n,"packages;",len(L),"different indexes; bytes: quarters",[L[len(L)*k//4] for k in (0,1,2,3)],L[-1]); print("cut short at the end of the held part:",sum(v[4] for v in out.values()))
import collections; print("versions",sorted(collections.Counter(v[0] for v in out.values()).items()))
