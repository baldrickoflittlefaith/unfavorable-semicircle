"""classes.py HEADS OUT.pkl : the entries of all held packages of versions 365 to 484, sorted by the kind of object: name number, flags, size, position. Prints counts only."""
import sys, os, pickle, struct, collections, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+"/../season15/ue4")
from uasset import parse
H=sys.argv[1]+"/"
C=collections.defaultdict(list); pk=collections.Counter()
for f in os.listdir(H):
    if "." in f: continue
    b=open(H+f,"rb").read()
    if b[:4]!=b"\xc1\x83\x2a\x9e": continue
    try:o=parse(b)
    except Exception: continue
    v=o["ver"]
    if not 365<=v<485 or o["io"]+28*o["ic"]>len(b): continue
    N=o["names"]; imp=[]
    for i in range(o["ic"]):
        a=struct.unpack_from("<iiiiiii",b,o["io"]+28*i); imp.append(N[a[5]] if a[5]<len(N) else "?")
    n=min(o["ec"],(len(b)-o["eo"])//68)
    if n<=0: continue
    A=np.frombuffer(b[o["eo"]:o["eo"]+68*n],"<i4").reshape(n,17).astype("i8")
    for c in set(A[:,0]):
        if c<0 and -c<=len(imp):
            m=A[:,0]==c; pk[imp[-c-1]]+=1; C[(imp[-c-1],v)].append(A[m][:,[2,3,4,5,6,7]])
P={k:v for k,v in C.items() if pk[k[0]]>=20}; pickle.dump(P,open(sys.argv[2],"wb")); print("kinds with version",len(P),"entries",sum(len(a) for v in P.values() for a in v))
